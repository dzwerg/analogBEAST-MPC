#include "../src/Beast.cpp"
#include <cassert>
#include <cstdio>
namespace original {
#define OP1F_NAMED(x)
#define abfield_render reference
#include "reference.h"
#undef abfield_render
}
int main(){
    Field m{};
    int p[38]={88,52,55,18,80,40,9,-7};
    std::copy_n(INIT,30,p+8);
    p[8+MOD1_SOURCE]=1; p[8+MOD1_DEPTH]=53;
    p[8+MOD1_DEST]=1; p[8+EGINT]=18;
    int a[128],b[128];
    for(int f=0;f<10;f++)for(int w=0;w<5;w++){
        Voice u{};original::Voice v{};
        p[8+FTYPE]=f;p[8+W1]=w;
        bool audible=false;
        for(int i=0;i<64;i++){
            Op1fVoiceBlock x{0,2,21426141u,i==0?5u:i==48?2u:0u,a,p,&u};
            m.abfield_render(&x);
            original::Op1fVoiceBlock y{0,2,x.step,x.events,b,p,&v};
            original::reference(&y);
            assert(!memcmp(a,b,sizeof a));
            for(int y:a)audible|=y!=0;
        }
        assert(audible);
    }
    Beast synth;
    assert(synth.numParams()==44);
    for(double rate:{44100.,48000.,96000.}){
        synth.prepare(rate,257);
        float l[257],r[257];float* outputs[]={l,r};
        mpc::ProcessContext c{};
        c.outputs=outputs;c.numOutputs=2;c.numFrames=257;
        mpc::MidiEvent events[8]{};
        for(int i=0;i<6;i++)events[i]={i*9,{144,(uint8_t)(50+i),(uint8_t)(75+i)},3};
        events[6]={80,{224,0,96},3};events[7]={100,{176,1,87},3};
        c.midi=events;c.numMidiEvents=8;
        synth.process(c);
        for(auto& k:synth.keys)assert(k.age && k.velocity>0);
        assert(synth.bends[0]==4096&&synth.wheel[0]==87);
        c.numMidiEvents=0;
        for(int i=0;i<10;i++){
            synth.set(13,i);
            synth.process(c);
            bool sound=false;
            for(int j=0;j<257;j++){
                assert(std::isfinite(l[j])&&l[j]==r[j]&&fabs(l[j])<=.981);
                sound|=l[j]!=0;
            }
            assert(sound);
        }
        events[0]={0,{176,123,0},3};c.numMidiEvents=1;
        synth.process(c);
        for(auto& k:synth.keys)assert(k.tail);
        synth.set(43,1);synth.set(43,0);synth.process(c);
        assert(!synth.getBool(43)&&synth.getInt(4)>=65);
    }
    printf("409600 FIELD samples identical. MIDI and host checks OK. sizeof Beast %zu bytes\n",sizeof(Beast));
}
