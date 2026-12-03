\\ PARI/GP 2.17.2. Run as gp -q -f abc_middle_prime_indices.gp.
\\ x,c,t are independent indeterminates. The main routine catches failures so
\\ the process exit status can be used in a shell.
{
verify_indices() =
  my(h=c^8-32*c^6+160*c^4-256*c^2+128);
  my(f=x^8-8*x^6*(c*x-1)+20*x^4*(c*x-1)^2-16*x^2*(c*x-1)^3+2*(c*x-1)^4);
  if(poldisc(f,x)!=2^24*h, error("octic polynomial discriminant"));
  if(polresultant(f,c*x-1,x)!=1, error("absolute unit norm"));
  if(poldisc(t^4-4*t^2+2,t)!=2^11, error("base discriminant"));
  my(g=t^4-32*t^3+160*t^2-256*t+128, alpha=Mod(t,g), tau=4/alpha-2);
  if(vector(4,j,polcoef(lift(tau^(j-1)),3,t)) != [0,-1/32,-1/8,-1/4], error("integral trace coefficients"));
  my(seeds=concat(vector(64,i,2*i+31), [1051,3445,3629,5753,9297,23173]), repeated=List());
  for(i=1,#seeds,
    my(C=seeds[i], value=subst(h,c,C), d=core(value), D=nfdisc(subst(f,c,C)));
    if(D!=2^24*d, error("field discriminant at ",C));
    my(j=sqrtint(value/d));
    if(j^2*d!=value,error("index"));
    if(j>1,listput(repeated,[C,j]));
  );
  if(valuation(subst(h,c,23173),31)!=3,error("odd-valuation control"));
  for(i=1,2,
    my(m=[97,193][i], quart=m*(x^4-32*x^3+160*x^2-256*x+128));
    my(ii=2560*m^2,jj=-229376*m^3,E=ellminimalmodel(ellinit([-27*ii,-27*jj])));
    my(rr=ellrank(E,3),tor=elltors(E),pt=hyperellratpoints(quart,100000,1));
    if(rr[1..2]!=[1,1]||tor[1]!=2||#pt==0,error("quartic rank or point at ",m));
    if(#hyperellratpoints(subst(quart,x,x^2),10000,1),error("unexpected bounded octic point"));
    print("twist ",m," minimal model ",E[1..5]," rank ",rr[1..2]," torsion ",tor[2]," rational point ",pt);
  );
  print("field discriminants checked: ",#seeds,"; nontrivial indices: ",Vec(repeated));
}
iferr(verify_indices(), E, print(E); quit(1));
quit(0);
