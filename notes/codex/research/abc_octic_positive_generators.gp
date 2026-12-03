\\ Generate totally positive generators for every split prime through 2371777.
\\ gp -q -f abc_octic_positive_generators.gp > generators.txt
\\ The independent Python check verifies every generator exactly.
polyfield=x^8-8*x^6+20*x^4-16*x^2+2;
bnf=bnfinit(polyfield,1);
rootelt=Mod(x,polyfield);
sg=rootelt^3-3*rootelt;
conj1(z)=subst(lift(z),x,sg);
us=vector(8);us[1]=1+rootelt;for(i=2,8,us[i]=conj1(us[i-1]));
sgns=matrix(8,8,i,j,Mod(nfeltsign(bnf,us[j])[i]<0,2));
invs=sgns^-1;
{
positivegen(q)=
  my(g=nfbasistoalg(bnf,bnfisprincipal(bnf,idealprimedec(bnf,q)[1],1)[2]));
  my(signs=nfeltsign(bnf,g),adj=lift(invs*vector(8,i,Mod(signs[i]<0,2))~));
  for(i=1,8,if(adj[i],g*=us[i]));
  if(nfeltnorm(bnf,g)!=q||vecmin(nfeltsign(bnf,g))<0,error("generator ",q));
  g;
}
{
genall()=
  forprime(q=3,2371777,
    if(q%32==1||q%32==31,
      my(g=lift(positivegen(q))); print(q," ",vector(8,i,polcoef(g,i-1,x)))
    )
  );
}
iferr(genall(), E, print(E); quit(1));
quit(0);
