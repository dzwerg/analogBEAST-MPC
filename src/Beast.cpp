// SPDX-License-Identifier: GPL-3.0-only
#include "mpc_plugin.h"
#include "field.h"
#include <algorithm>
#include <cmath>
#include <cstring>

// WEB engine.js envelope curves, in FIELD units.
static double seconds(int x, const double (&y)[6]){
    const int axis[]={64,4096,8192,12288,15040,16320};
    int j=1;
    while(j<5 && x>axis[j]) ++j;
    return y[j-1]+(y[j]-y[j-1])*(x-axis[j-1])/(axis[j]-axis[j-1]);
}
struct Beast : mpc::Plugin {
    static mpc::PluginInfo info(){
        mpc::PluginInfo i;
        i.name="ANALOGBEAST"; i.vendor="dzwerg";
        i.uniqueId=MPC_FOURCC('A','b','M','1');
        i.version=101; i.isInstrument=true; i.numInputs=0; i.numOutputs=2;
        return i;
    }
    Beast():mpc::Plugin(info()){
        using namespace mpc;
#include "params.inc"
        auto trigger=boolParam("random","Random",false);
        trigger.automatable=false;
        addParam(trigger);
    }
    // Keep the existing preset ID and parameter order. A gesture can start
    // and finish between two process calls, so capture its rising edge here.
    static constexpr int triggerIndex=43;
    std::atomic<bool> pressed{false};
    std::atomic<unsigned> pending{0};
    void parameterChanged(int index,float value) override {
        if(index!=triggerIndex)return;
        const bool down=value>=0.5f;
        if(!pressed.exchange(down) && down)pending.fetch_add(1);
    }
    struct Key {
        Voice state{};
        unsigned age=0, events=0;
        int note=0,ch=0;
        float velocity=0,amp=0;
        bool attack=false,tail=false;
    } keys[6];
    Field field{};
    unsigned age=0,seed=192736;
    int bends[16]{},wheel[16]{};
    double pos=128,ratio=2;
    float mix[160]{},kernel[256][32]{};
    void prepare(double rate,int) override {
        ratio=88200/rate;
        const double cut=0.92*std::min(1.,1/ratio);
        for(int p=0;p<256;p++){
            double sum=0;
            for(int k=0;k<32;k++){
                double x=k-15-p/256., a=3.141592653589793*x;
                sum+=kernel[p][k]=(.5+.5*cos(a/16))*(x==0?cut:sin(a*cut)/a);
            }
            for(float& w:kernel[p])w/=sum;
        }
        reset();
    }
    void reset() override {
        for(auto& k:keys)k=Key{};
        for(int& b:bends)b=0;
        for(int& w:wheel)w=0;
        field.last_pitch[0]=0;
        pos=128; age=0;
        set(triggerIndex,0);
        pending.store(0);
        std::fill_n(mix,160,0.f);
    }
    void midi(const mpc::MidiEvent& e){
        int c=e.channel();
        if(e.isPitchBend())bends[c]=e.pitchBend();
        if(e.isController()&&e.controller()==1)wheel[c]=e.controllerValue();
        for(auto& k:keys)if(k.age && k.ch==c && (e.isAllNotesOff()||
           ((e.isNoteOff()||e.isNoteOn())&&k.note==e.note()))){
            if(e.isAllNotesOff()&&e.controller()==120)k=Key{};
            else { k.tail=true; k.events|=2; }
        }
        if(!e.isNoteOn())return;
        Key* next=keys;
        for(auto& k:keys){
            if(!k.age){next=&k;break;}
            if(k.tail!=next->tail?k.tail:k.age<next->age)next=&k;
        }
        *next=Key{};
        next->age=++age; next->ch=c; next->note=e.note();
        next->velocity=e.velocity()/127.f; next->attack=true; next->events=5;
    }
    void randomize(){
        for(int i=0;i<38;i++)setNormalised(i,(noise32(&seed)>>8)/16777216.f);
        set(0,45+noise32(&seed)%83); set(4,65+noise32(&seed)%36);
        set(6,getInt(6)>>3); set(26,getInt(26)>>2);
        set(38,64+noise32(&seed)%4017);set(39,64+noise32(&seed)%16257);
        set(40,10000+noise32(&seed)%20000);set(41,10000);set(42,23909);
    }
    void block(){
        std::copy_n(mix+128,32,mix);
        std::fill_n(mix+32,128,0.f);
        int p[38],out[128];
        for(int i=0;i<38;i++)p[i]=getInt(i);
        const float atk=1/std::max(1.,88200*seconds(getInt(38),{0,.02,.25,4,4+9.*2752/4032,13}));
        const float dec=1-pow(.001,1/(88200*seconds(getInt(39),{.1,.6,1.4,3.7,3.7+19.3*2752/4032,23})));
        const float sus=getInt(40)/32767.f;
        const float rel=pow(.001,1/(88200*seconds(getInt(41),{24,3.6,1.4,.6,.2,.04})));
        const float gain=getInt(42)*(.55f/32767);
        for(unsigned j=0;j<6;j++){
            auto& k=keys[j];
            if(!k.age)continue;
            unsigned step=std::lround(4294967296.*440/88200*exp2((k.note-69+bends[k.ch]/4096.)/12));
            p[11]=std::min(127,getInt(11)+wheel[k.ch]);
            Op1fVoiceBlock b{0,j,step,k.events,out,p,&k.state};
            field.abfield_render(&b);
            k.events=0;
            for(int i=0;i<128;i++){
                if(k.tail && k.amp>0)k.amp*=rel;
                else if(k.attack){k.amp=std::min(1.f,k.amp+atk);k.attack=k.amp<1;}
                else k.amp+=(sus-k.amp)*dec;
                if((k.tail||(!k.attack&&!sus))&&k.amp<.0001f){k.age=0;break;}
                mix[32+i]+=out[i]*(1.f/2147483648.f)*k.amp*k.velocity*gain;
            }
        }
    }
    void process(mpc::ProcessContext& ctx) override {
        // Consume at most one press per block, even for rapid repeated taps.
        if(pending.load()){
            pending.fetch_sub(1);
            randomize();
            for(int i=0;i<triggerIndex;++i)notifyHostParameterChanged(i);
            requestDisplayUpdate();
        }
        int e=0;
        for(int i=0;i<ctx.numFrames;i++){
            while(e<ctx.numMidiEvents&&ctx.midi[e].sampleOffset<=i)midi(ctx.midi[e++]);
            while(pos>=128){block();pos-=128;}
            int start=int(pos);
            auto& taps=kernel[int((pos-start)*256)];
            float y=0;
            for(int j=0;j<32;j++)y+=mix[start+j]*taps[j];
            float x=std::abs(y)-.75f;
            if(x>0)y=std::copysign(.75f+.23f*x/(.23f+x),y);
            for(int c=0;c<ctx.numOutputs;c++)ctx.outputs[c][i]=y;
            pos+=ratio;
        }
    }
};
MPC_PLUGIN_ENTRY(Beast)
