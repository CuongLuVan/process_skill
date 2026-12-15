#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path');
const core=require('../assets/design-viewer.js');
function build(input,output,preview=false){
  const model=core.validate(JSON.parse(fs.readFileSync(input,'utf8')));
  if(model.is_template&&!preview)throw Error('Template requires --template-preview; no customer design is generated.');
  if(!model.is_template){
    if(!model.project_id.trim())throw Error('project_id is required');
    const required=model.stage==='architecture'?['requirement','specification']:['requirement','specification','architecture'];
    for(const stage of required){const baseline=model.baselines.find(b=>b.stage===stage);if(!baseline||!baseline.version||!baseline.manifest_path||!baseline.approval_id||!/^[a-f0-9]{64}$/i.test(baseline.manifest_sha256))throw Error('Missing baseline metadata for '+stage);}
  }
  const target=path.resolve(output);
  if(fs.existsSync(target)&&fs.readdirSync(target).length)throw Error('Output directory must be new or empty; nothing overwritten.');
  const assets=path.resolve(__dirname,'../assets');
  const encoded=JSON.stringify(model).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
  const html=fs.readFileSync(path.join(assets,'design-viewer.html'),'utf8').replace('<script id="design-data" type="application/json">null</script>','<script id="design-data" type="application/json">'+encoded+'</script>');
  fs.mkdirSync(target,{recursive:true});
  fs.writeFileSync(path.join(target,'report.html'),html);
  fs.copyFileSync(path.join(assets,'design-viewer.css'),path.join(target,'design-viewer.css'));
  fs.copyFileSync(path.join(assets,'design-viewer.js'),path.join(target,'design-viewer.js'));
  fs.writeFileSync(path.join(target,'design-model.json'),JSON.stringify(model,null,2)+'\n');
  fs.writeFileSync(path.join(target,'report.md'),core.markdown(model));
  return target;
}
if(require.main===module){
  try{
    const args=process.argv.slice(2),get=key=>args[args.indexOf(key)+1];
    if(!args.includes('--input')||!args.includes('--output')||!get('--input')||!get('--output'))throw Error('Usage: node build-report.cjs --input model.json --output new-directory [--template-preview]');
    process.stdout.write(build(get('--input'),get('--output'),args.includes('--template-preview'))+'\n');
  }catch(e){process.stderr.write('ERROR: '+e.message+'\n');process.exitCode=1;}
}
module.exports={build};
