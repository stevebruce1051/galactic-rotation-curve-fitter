function velocity(model,p,[r,v,e,g,s,b]){
 let u=g*Math.abs(g)+p.ml*(s*Math.abs(s)+1.4*b*Math.abs(b));
 if(model==='MOND'&&u>0)u/=-Math.expm1(-Math.sqrt(u/(3702.813097788*r)));
 if(p.rs){
 const x=r/p.rs;
 let f;
 if(model==='NFW')f=Math.log1p(x)-x/(1+x);
 if(model==='Burkert')f=x<.001?x**3/3-x**4/4:(2*Math.log1p(x)+Math.log1p(x*x)-2*Math.atan(x))/4;
 if(model==='Einasto'){
 let a=3/p.alpha,z=2*x**p.alpha/p.alpha,term=1,sum=1;
 if(z>160){
   let q=(160*p.alpha/2)**(1/p.alpha);
   f=q**3*Math.exp(2/p.alpha-160)/3;z=160
 }else f=x**3*Math.exp(2/p.alpha-z)/3;
 for(let j=1;j<500;j++){term*=z/(a+j);sum+=term;if(term<1e-13*sum)break}
 f*=sum
 }
 u+=4.30091727e-6*4*Math.PI*p.rho*p.rs**3*f/r;
 }
 if(!Number.isFinite(u)||u<0)throw Error();
 return Math.sqrt(u)
}
