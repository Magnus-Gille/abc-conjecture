function base(a,b) {
  const A=a**4n+45n*b**4n, B=a**4n-45n*b**4n, s=a*b, W=2n*s*B;
  const Z=A**3n+66n*s*s*B*B-1620n*A*s**4n, H=Z-64n*W*W, G=A*A+540n*s**4n;
  const R=H*G, T=W*(3n*H*H+4n*H*Z+8n*Z*Z);
  if(64n*G**3n!==9n*H*H+15n*H*Z+40n*Z*Z || R**3n+T*T!==Z**5n)throw Error("polynomial identity");
  return [R,T,Z];
}

function verifyEndpoint() {
  const u = 5n ** 18n;
  const v = 7n ** 15n;
  const x = 144n * u**5n, y = v**5n;
  const Q = x*x + 11n*x*y - y*y;
  const R = -(x**4n - 228n*x**3n*y + 494n*x*x*y*y + 228n*x*y**3n + y**4n);
  const T = x**6n + 522n*x**5n*y - 10005n*x**4n*y*y - 10005n*x*x*y**4n - 522n*x*y**5n + y**6n;
  const Z = 12n*u*v*Q;
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
  if (R<=0n || T<=0n || Z<=0n || gcd(R,Z)!==1n || R**3n+T*T!==Z**5n || Q%1331n!==0n) throw Error("triple");
  const bound = 210n * (Q/121n) * R * T;
  if (4n*Z**5n<=7n*bound) throw Error("radical bound");
  return {digits:[R,T,Z,Z**5n].map(w=>String(w).length),ratioLowerScaled1e6:String(1000000n*Z**5n/bound),elevenFourth:String(Q%14641n)};
}

function checkThreeSquares(){
 const u=2n**42n*3n**6n*17n**7n,v=5n**19n*23n**8n;
 const x=144n*u**5n,y=v**5n;
 const q=x*x+11n*x*y-y*y;
 const R=-(x**4n-228n*x**3n*y+494n*x*x*y*y+228n*x*y**3n+y**4n);
 const T=x**6n+522n*x**5n*y-10005n*x**4n*y*y-10005n*x*x*y**4n-522n*x*y**5n+y**6n;
 const Z=12n*u*v*q, M=Z**5n;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 if(R<=0n||T<=0n||Z<=0n||R**3n+T*T!==M||gcd(R,Z)!==1n)throw Error("primitive triple");
 const units=[R,T,Z].map((a,i)=>{const p=[29n,13n,19n][i];if(a%(p*p)||!(a%(p**3n)))throw Error("valuation");return Number(a/(p*p)%p)});
 const upper=11730n*R*T*q/7163n;
 if(2n*upper>=M)throw Error("endpoint ratio");
 return {units,digits:[R,T,Z,M].map(z=>String(z).length),lowerMillionths:String(M*1000000n/upper)};
}

function verifyLocalExample() {
 const a=7164n,b=14327n,u=135n*a**2838n,v=b**2633n;
 if(!(5n*u>4n*v && 100n*u<81n*v))throw Error("archimedean interval");
 const x=144n*u**5n,y=v**5n,z=12n*u*v*(x*x+11n*x*y-y*y);
 const r=-(x**4n-228n*x**3n*y+494n*x*x*y*y+228n*x*y**3n+y**4n);
 const t=x**6n+522n*x**5n*y-10005n*x**4n*y*y-10005n*x*x*y**4n-522n*x*y**5n+y**6n;
 if(r<=0n||t<=0n||z<=0n||r**3n+t*t!==z**5n)throw Error("model");
 const q=[r,t,z].map((j,i)=>{const p=[29n,13n,19n][i];if(j%(p*p)!==0n||j%(p**3n)===0n)throw Error("valuation");return String(j/(p*p)%p)});
 return {unitResidues:q,inputExponents:[2838,2633],verified:true};
}

for (let u = 0n; u <= 60n; ++u) base(u, 1n);
console.log("Homogeneous identities checked at 61 distinct arguments.");
console.log(verifyEndpoint(), checkThreeSquares(), verifyLocalExample());
