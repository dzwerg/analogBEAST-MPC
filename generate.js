import {specs,factory} from './web/patches.js'
import {writeFileSync as write} from 'node:fs'
import {preset} from './preset.js'
const json=x=>JSON.stringify(x,null,2)+'\n'
const defs=[]
specs.forEach(({label,min,max,options},i)=>{
  if(i===21)return
  const d=factory[0].values[i]
  const args='"p'+i+'","'+label+'",'
  defs.push('addParam('+(options&&!min?'choiceParam('+args+'{'+options.map(x=>JSON.stringify(x)).join(',')+'},'+d:'intParam('+args+[min,max,d])+'));')
})
write('src/params.inc',defs.join('\n')+'\n')
write('presets/presets.json',json({presets:factory.map(preset)}))
const page=(name,ids)=>({name,background:name+'.png',controls:ids.map(i=>{
  if(i===21)return {param:'Random',widget:'switch'}
  const {label,options,min}=specs[i]
  return {param:label,widget:options&&!min&&options.length<=4?'switch':'knob'}
})})
write('ui.json',json({
  qlinkGroups:'rows',knobImage:'dial.png',knobFrames:127,
  kit:{theme:'amber',accent:'ffff622e'},
  style:{background:'fff2f1eb',text:'ff121212',muted:'ff252525',accent:'ffff622e'},
  pages:[
    page('OSC',[8,2,3,4,9,7,12,5,10,11,6,43]),
    page('MIX',[4,5,6,43,23,24,25,26,29,30,27,28]),
    page('FILTER',[13,0,1,14,15,22,16,3,17,18,19,20]),
    page('MOD',[31,32,33,37,34,35,36,38]),
    page('AMP',[39,40,41,42,43,0,1,21])
  ]
}))
