import {specs,validPatch} from './web/patches.js'
import {importField,exportField,importWeb,webPatch} from './web/field.js'
import {readFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
export function preset(p,number=0){
  if(!validPatch(p))throw Error('Invalid patch')
  const values={}
  specs.forEach(({options,min},i)=>{
    if(i!==21) values['p'+i]=options&&!min?options[p.values[i]]:p.values[i]
  })
  return {name:p.name,number,values}
}
export function unpack({name,values}){
  const p={name,values:specs.map(({options,min},i)=>{
    const x=values['p'+i]
    return i===21?0:options&&!min?options.indexOf(x):x
  })}
  if(!validPatch(p))throw Error('Incomplete MPC preset')
  return p
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
  const [target,file,index='0']=process.argv.slice(2)
  const doc=JSON.parse(readFileSync(file,'utf8'))
  const p=doc.presets?unpack(doc.presets[index]):doc.version===1?importWeb(doc):importField(doc)
  const convert={web:webPatch,field:exportField,mpc:p=>({presets:[preset(p)]})}
  console.log(JSON.stringify(convert[target](p),null,2))
}
