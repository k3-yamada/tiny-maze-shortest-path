from glob import*
d,=glob('/input/*')
_,*r=open(d)
while r:
 v,p=map(int,r[0].split());p+=1;s="".join(r[1:v+1])+'#'*p;r=r[v+1:];b=0;a=g={s.find('S')}
 while a and {s.find('E')}-a:a={n+i for n in a for i in(1,-1,p,-p)if s[n+i]>'#'}-g;b+=1;g|=a
 print(a and b or -1,file = open('/output/'+d[7:-2]+'out','a'))