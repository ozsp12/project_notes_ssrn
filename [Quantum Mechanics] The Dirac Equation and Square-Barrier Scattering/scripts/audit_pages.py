import fitz,numpy as np,csv
pdf=fitz.open('dirac_equation.pdf')
h=698.36421/1.00375
top=(72.27-26.74559+15.8+11.38109)/1.00375
bottom=777.965
print(len(pdf),top,bottom)
with open('page_audit.csv','w') as f:
 w=csv.writer(f);w.writerow(['page','text_block_height_bp','last_ink_bp','blank_bp','blank_percent'])
 for i,p in enumerate(pdf):
  if i+1==len(pdf):break
  sc=4
  pix=p.get_pixmap(matrix=fitz.Matrix(sc,sc),colorspace=fitz.csGRAY,clip=fitz.Rect(44,bottom-180,550,bottom-1))
  y=np.where(np.frombuffer(pix.samples,np.uint8).reshape(pix.height,-1).min(1)<180)[0]
  end=(y[-1]+1+pix.y)/sc if len(y) else max(z[3] for z in p.get_text('words') if z[3]<bottom-1)
  g=(bottom-end)*100/h
  w.writerow([i+1,round(h,3),end,round(bottom-end,3),round(g,3)])
  if g>=5:print(i+1,round(g,2),p.get_text()[-65:])
