const fs=require('fs'),vm=require('vm'),assert=require('assert');
const page=fs.readFileSync('Explore.html','utf8').split('<script>')[1].split('</script>')[0];
let elements={};
const document={getElementById(id){return elements[id]??={value:id==='gal'?'DDO154':'',checked:false}}};
vm.runInNewContext(page+`
let count=0;
for(let [name,o] of Object.entries(cache)){
 obj=o; draw();
 assert(!/NaN|Infinity/.test(get('plot').innerHTML));
 for(let a of o.results)if(a.curve){
  let p={ml:.5,...a};
  o.data.forEach((row,i)=>{
    let v=velocity(a.model,p,row);
    assert(Math.abs(v-a.curve[i])<1e-4,name+' '+a.model+' '+v+' '+a.curve[i]);count++
  })
 }
}
console.log('SVG render calls',Object.keys(cache).length,'matched speeds',count);
`,{document,console,assert,URLSearchParams});
assert(elements.stats.innerHTML.includes('Burkert'));
