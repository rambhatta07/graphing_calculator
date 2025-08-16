var=StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "y\N{SUPERSCRIPT TWO}+x\N{SUPERSCRIPT TWO}=a\N{SUPERSCRIPT TWO}" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitcircxy).grid(row=3,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= circle).grid(row=3,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=4,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitcircxy():    
    global wrong_variable1
    global frame ,name_var,passw_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
    except Exception as e:
       wrong_variable1.set(e)
    if (not a):
       wrong_variable1.set("Enter values")    
    else:
       conic=x**2+y**2-a**2
       radius=a
       center=(0,0)
       returnval=[("Conic:",conic),("Center:",str(center)),("Radius:",a)]
       conictangnor(0,returnval)
       sys_exit()

def circxyhk():
    global frame ,name_var,passw_var
    global wrong_variable1, h_var, k_var
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    name_var=StringVar()
    passw_var=StringVar()
    h_var=StringVar()
    k_var=StringVar()
    label1 = Label(frame,bg='white',text = "(x-h)\N{SUPERSCRIPT TWO}+(y-k)\N{SUPERSCRIPT TWO}=a\N{SUPERSCRIPT TWO}"  ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    h_label = Label(frame,bg='white', text = 'Enter h: ' ).grid(row=3,column=0)
    h_entry = Entry(frame,textvariable = h_var ).grid(row=3,column=1)
    k_label = Label(frame,bg='white', text = 'Enter k: ').grid(row=4,column=0)
    k_entry=Entry(frame, textvariable = k_var).grid(row=4,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitcircxyhk).grid(row=5,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= circle).grid(row=5,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=6,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitcircxyhk():
    global h_var, k_var
    global wrong_variable1
    global frame ,name_var,passw_var
    wrong_variable1.set("")
    try:
       a=float(name_var.get())
       h=float(h_var.get())
       k=float(k_var.get())
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,h,k]):
       wrong_variable1.set("Enter values")    
    else:
       conic=(x-h)**2+(y-k)**2-a**2
       conic=expand(conic)
       center=(h,k)
       returnval=[("Conic:",conic),("Center:",str(center)),("Radius:",a)]
       conictangnor(0,returnval)
       sys_exit()

def exp_exp_circ():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var
    global wrong_variable1
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    a_var,b_var,c_var,d_var,e_var,f_var,passw_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    label1 = Label(frame,bg='white',text = "ax\N{SUPERSCRIPT TWO} + 2bxy + cy\N{SUPERSCRIPT TWO} + 2dx + 2ey +f" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    f_label = Label(frame,bg='white', text = 'Enter f: ' ).grid(row=6,column=0)
    f_entry = Entry(frame,textvariable = f_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitexp_exp_circ).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= circle).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitexp_exp_circ():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var,passw_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       f=float(f_var.get())
       delta=a*c*f+2*d*e*b-a*e**2-c*d**2-f*b**2
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,f]):
       wrong_variable1.set("Enter values")
    elif not((delta)!=0 and b==0 and a==c and d**2+e**2-f<0):
       wrong_variable1.set("Not a circle")
    else:
       exp=a*x**2 + 2*b*x*y + c*y**2 + 2*d*x + 2*e*y +f
       returnval=[("Conic:",conic)]
       conictangnor(0,returnval)
       sys_exit()

def hyperbola():
    global frame 
    frame.destroy()
    frame = Frame(conic)
    Label(frame,bg='white', text="Hyperbola").grid(row=0, column=0, pady=30)     
    Button(frame, text="x\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - y\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= hypxy).grid(row=3, column=0, padx=5)
    Button(frame, text="(y-k)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - (x-h)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= hypyxhk).grid(row=4, column=0, padx=5)
    Button(frame, text="y\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - x\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= hypyx).grid(row=5, column=0, padx=5)
    Button(frame, text="(x-h)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - (y-k)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= hypxyhk).grid(row=6, column=0, padx=5)
    Button(frame, text="Directrix and Focus Expressions", width=30,command= focus_directrix_ellipse).grid(row=7, column=0, padx=5)
    Button(frame, text="General Expression",     width=30,command= exp_exp_hyp).grid(row=8, column=0, padx=5)
    Button(frame, text="Back",     width=30,command= conic1).grid(row=9, column=0, padx=5)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")
    
ran_var=1

def hypxy():
    global frame ,name_var,passw_var,ran_var
    global wrong_variable1
    ran_var=StringVar()
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    name_var=StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "x\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - y\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)    
    back_btn= Button(frame, text="OK",     width=30,command= submithypxy).grid(row=4,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=4,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=5,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submithypxy():    
    global wrong_variable1
    global frame ,name_var,passw_var,ran_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
       
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b]):
       wrong_variable1.set("Enter values")    
    else:
       conic=(x/a)**2-(y/b)**2-1
       ec=(1+(b/a)**2)**0.5
       focus1=(a*ec,0)
       dix1=x-a/ec
       focus2=(-a*ec,0)
       dix2=x+a/ec
       center=(0,0)
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()

def hypyx():
    global frame ,name_var,passw_var,ran_var
    global wrong_variable1
    ran_var=StringVar()
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    name_var=StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "y\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - x\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)    
    back_btn= Button(frame, text="OK",     width=30,command= submithypyx).grid(row=4,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=4,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=5,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submithypyx():    
    global wrong_variable1
    global frame ,name_var,passw_var, ran_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
       
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b]):
       wrong_variable1.set("Enter values")    
    else:
       conic=(y/a)**2-(x/b)**2-1
       ec=(1+(b/a)**2)**0.5
       focus1=(0,a*ec)
       dix1=y-a/ec
       focus2=(0,-a*ec)
       dix2=y+a/ec
       center=(0,0)
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()
       
def hypxyhk():
    global frame ,name_var,passw_var
    global wrong_variable1, h_var, k_var, ran_var
    ran_var=StringVar()
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    name_var=StringVar()
    passw_var=StringVar()
    h_var=StringVar()
    ran_var=StringVar()
    k_var=StringVar()
    label1 = Label(frame,bg='white',text = "(x-h)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - (y-k)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)
    h_label = Label(frame,bg='white', text = 'Enter h: ' ).grid(row=4,column=0)
    h_entry = Entry(frame,textvariable = h_var ).grid(row=4,column=1)
    k_label = Label(frame,bg='white', text = 'Enter k: ').grid(row=5,column=0)
    k_entry=Entry(frame, textvariable = k_var).grid(row=5,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submithypxyhk).grid(row=6,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=6,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=7,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submithypxyhk():
    global h_var, k_var
    global wrong_variable1
    global frame ,name_var,passw_var, ran_var
    ran_var=StringVar()
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
       h=float(h_var.get())
       h=float(h)
       k=float(k_var.get())
       k=float(k)
       
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b,h,k]):
       wrong_variable1.set("Enter values")    
    else:
       conic=((x-h)/a)**2-((y-k)/b)**2-1
       ec=(1+(b/a)**2)**0.5
       focus1=(a*ec+h,k)
       dix1=(x-h)-a/ec
       focus2=(-a*ec+h,k)
       dix2=(x-h)+a/ec
       center=(h,k)      
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()

def hypyxhk():
    global frame ,name_var,passw_var
    global wrong_variable1, h_var, k_var, ran_var
    ran_var=StringVar()
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    name_var=StringVar()
    passw_var=StringVar()
    h_var=StringVar()
    ran_var=StringVar()
    k_var=StringVar()
    label1 = Label(frame,bg='white',text = "(y-k)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - (x-h)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)
    h_label = Label(frame,bg='white', text = 'Enter h: ' ).grid(row=4,column=0)
    h_entry = Entry(frame,textvariable = h_var ).grid(row=4,column=1)
    k_label = Label(frame,bg='white', text = 'Enter k: ').grid(row=5,column=0)
    k_entry=Entry(frame, textvariable = k_var).grid(row=5,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submithypyxhk).grid(row=6,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=6,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=7,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submithypyxhk():
    global h_var, k_var
    global wrong_variable1
    global frame ,name_var,passw_var, ran_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
       h=float(h_var.get())
       h=float(h)
       k=float(k_var.get())
       k=float(k)
       
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b,h,k]):
       wrong_variable1.set("Enter values")    
    else:
       conic=((y-k)/a)**2-((x-h)/b)**2-1
       ec=(1+(b/a)**2)**0.5
       focus1=(h,a*ec+k)
       dix1=(y-k)-a/ec
       focus2=(h,-a*ec+k)
       dix2=(y-k)+a/ec
       center=(h,k)
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()
       
       
def focus_directrix_hyperbola():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var, ec_var
    global wrong_variable1
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    a_var,b_var,c_var,d_var,e_var,f_var,ec_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "Directrix: ax+by+c and Focus: (d,e)" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    ec_label = Label(frame,bg='white', text = 'Enter eccentricity: ' ).grid(row=6,column=0)
    ec_entry = Entry(frame,textvariable = ec_var ).grid(row=6,column=0)
    back_btn= Button(frame, text="OK",     width=30,command=  submitfocus_directrix_hyperbola).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitfocus_directrix_hyperbola():
    global frame , a_var, b_var, c_var, d_var, e_var,passw_var,ec_var, passw_var,name_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       ec=float(ec_var.get())
       
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,ec]):
       wrong_variable1.set("Enter values")
    elif ec<1:
       wrong_variable1.set("Enter value for eccentricity greater than 1")
    
       
    else:
       focus=(d,e)
       dix=a*x+b*y+c
       dix=a*x+b*y+c
       exp=(x-d)**2+(y-e)**2-ec**2*(((a*x+b*y+c)**2)/(a**2+b**2))
       exp= expand(exp)
       returnval=[("Conic:",exp),("Center:",center),("Focus:",focus),("Directrix: ",dix),("Eccentricity: ",ec)]
       conictangnor(0,returnval)
       sys_exit()
       
def exp_exp_hyp():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var
    global wrong_variable1
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    a_var,b_var,c_var,d_var,e_var,f_var,passw_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    label1 = Label(frame,bg='white',text = "ax\N{SUPERSCRIPT TWO} + 2bxy + cy\N{SUPERSCRIPT TWO} + 2dx + 2ey +f" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    f_label = Label(frame,bg='white', text = 'Enter f: ' ).grid(row=6,column=0)
    f_entry = Entry(frame,textvariable = f_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitexp_exp_hyp).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitexp_exp_hyp():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var,passw_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       f=float(f_var.get())
       
       delta=a*c*f+2*d*e*b-a*e**2-c*d**2-f*b**2
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,f]):
       wrong_variable1.set("Enter values")
    elif not((delta)!=0 and (b**2>a*c)):
       wrong_variable1.set("Not a hyperbola")
    else:
       exp=a*x**2 + 2*b*x*y + c*y**2 + 2*d*x + 2*e*y +f
       returnval=[("Conic:",exp)]
       conictangnor(0,returnval)
       sys_exit()
       
def ellipse():
    global frame 
    frame.destroy()
    frame = Frame(conic)
    Label(frame,bg='white', text="Ellipse").grid(row=0, column=0, pady=30)
    Button(frame, text="x\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} + y\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= ellxy).grid(row=3, column=0, padx=5)
    Button(frame, text="(x-h)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} + (y-k)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1",     width=30,command= ellxyhk).grid(row=4, column=0, padx=5)
    Button(frame, text="Directrix and Focus Expressions", width=30,command= focus_directrix_ellipse).grid(row=5, column=0, padx=5)
    Button(frame, text="General Expression",     width=30,command= exp_exp_ell).grid(row=6, column=0, padx=5)
    Button(frame, text="Back",     width=30,command= conic1).grid(row=7, column=0, padx=5)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def ellxy():
    global frame ,name_var,passw_var,ran_var
    global wrong_variable1
    wrong_variable1=StringVar()
    ran_var=StringVar()
    frame.destroy()
    frame = Frame(conic)    
    name_var=StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "x\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} + y\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)    
    back_btn= Button(frame, text="OK",     width=30,command= submithypxy).grid(row=4,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=4,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=5,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitellxy():    
    global wrong_variable1
    global frame ,name_var,passw_var,ran_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b]):
       wrong_variable1.set("Enter values")    
    else:
       conic=(x/a)**2+(y/b)**2-1
       ec=(1-(b/a)**2)**0.5
       focus1=(a*ec,0)
       dix1=x-a/ec
       focus2=(-a*ec,0)
       dix2=x+a/ec
       if b>a:
          ec=(1-(a/b)**2)**0.5
          focus1=(0,b*ec)
          dix1=y-b/ec
          focus2=(0,-b*ec)
          dix2=y+b/ec
       center=(0,0)
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()
       
def hypxyhk():
    global frame ,name_var,passw_var
    global wrong_variable1, h_var, k_var, ran_var
    wrong_variable1=StringVar()
    ran_var=StringVar()
    frame.destroy()
    frame = Frame(conic)
    name_var=StringVar()
    passw_var=StringVar()
    h_var=StringVar()
    ran_var=StringVar()
    k_var=StringVar()
    label1 = Label(frame,bg='white',text = "(x-h)\N{SUPERSCRIPT TWO}/a\N{SUPERSCRIPT TWO} - (y-k)\N{SUPERSCRIPT TWO}/b\N{SUPERSCRIPT TWO} = 1" ).grid(row=0,column=1)
    name_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    name_entry = Entry(frame,textvariable = name_var ).grid(row=1,column=1)
    ran_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    ran_entry = Entry(frame,textvariable = ran_var ).grid(row=2,column=1)
    h_label = Label(frame,bg='white', text = 'Enter h: ' ).grid(row=4,column=0)
    h_entry = Entry(frame,textvariable = h_var ).grid(row=4,column=1)
    k_label = Label(frame,bg='white', text = 'Enter k: ').grid(row=5,column=0)
    k_entry=Entry(frame, textvariable = k_var).grid(row=5,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submithypyxhk).grid(row=6,column=1)
    sub_btn= Button(frame, text="Back",     width=30,command= hyperbola).grid(row=6,column=0)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=7,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submithypxyhk():
    global h_var, k_var
    global wrong_variable1
    global frame ,name_var,passw_var, ran_var
    wrong_variable1.set("")
    try:
       a=name_var.get()
       a=float(a)
       b=ran_var.get()
       b=float(b)
       h=float(h_var.get())
       h=float(h)
       k=float(k_var.get())
       k=float(k)
       
    except Exception as e:
       wrong_variable1.set(e)
    if ('' in [a,b,h,k]):
       wrong_variable1.set("Enter values")      
    else:
       conic=((x-h)/a)**2-((y-k)/b)**2-1
       ec=(1+(b/a)**2)**0.5
       focus1=(h,a*ec+k)
       dix1=(x-h)-a/ec
       focus2=(h,-a*ec+k)
       dix2=(x-h)+a/ec
       center=(h,k)
       returnval=[("Conic:",conic),("Center:",center),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec),("Length of Tranverse Axis:",2*a),("Length Of Conjugate Axis:",2*b)]
       conictangnor(0,returnval)
       sys_exit()

def focus_directrix_ellipse():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var, ec_var
    global wrong_variable1
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    a_var,b_var,c_var,d_var,e_var,f_var,ec_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "Directrix: ax+by+c and Focus: (d,e)" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    ec_label = Label(frame,bg='white', text = 'Enter eccentricity: ' ).grid(row=6,column=0)
    ec_entry = Entry(frame,textvariable = ec_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command=  submitfocus_directrix_ellipse).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= ellipse).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitfocus_directrix_ellipse():
    global frame , a_var, b_var, c_var, d_var, e_var,passw_var,ec_var, passw_var,name_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       ec=float(ec_var.get())
       
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,ec]):
       wrong_variable1.set("Enter values")
    elif ec>=1 or ec<=0:
       wrong_variable1.set("Enter value for eccentricity between 0 &1")
    else:
       focus=(d,e)
       dix=a*x+b*y+c
       dix=a*x+b*y+c
       exp=(x-d)**2+(y-e)**2-ec**2*(((a*x+b*y+c)**2)/(a**2+b**2))
       exp= expand(exp)
       returnval=[("Conic:",conic),("Focus:",str(focus2)+','+str(focus1)),("Directrix:",str(dix2)+','+str(dix1)),("Eccentricity: ",ec)]
       conictangnor(0,returnval)
       sys_exit()
       
def exp_exp_ell():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var
    global wrong_variable1
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    a_var,b_var,c_var,d_var,e_var,f_var,passw_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    label1 = Label(frame,bg='white',text = "ax\N{SUPERSCRIPT TWO} + 2bxy + cy\N{SUPERSCRIPT TWO} + 2dx + 2ey +f" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    f_label = Label(frame,bg='white', text = 'Enter f: ' ).grid(row=6,column=0)
    f_entry = Entry(frame,textvariable = f_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitexp_exp_ell).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= ellipse).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitexp_exp_ell():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var,passw_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       f=float(f_var.get())
       
       delta=a*c*f+2*d*e*b-a*e**2-c*d**2-f*b**2
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,f]):
       wrong_variable1.set("Enter values")
    elif not((delta)!=0 and (b**2<a*c)):
       wrong_variable1.set("Not a ellipse")
    else:
       exp=a*x**2 + 2*b*x*y + c*y**2 + 2*d*x + 2*e*y +f
       returnval=[("Conic:",conic)]
       conictangnor(0,returnval)
       sys_exit()

def posl():
    global frame 
    frame.destroy()
    frame = Frame(conic)
    Label(frame,bg='white', text="Pair Of Straight Lines").grid(row=0, column=0, pady=30)
    Button(frame, text="Line1: ax+by+c and Line2: dx+ey+f",     width=30,command= two_lines).grid(row=3, column=0, padx=5)
    Button(frame, text="General Expression",     width=30,command= exp_exp_posl).grid(row=4, column=0, padx=5)
    Button(frame, text="Back",     width=30,command= conic1).grid(row=5, column=0, padx=5)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def two_lines():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var, ec_var
    global wrong_variable1
    wrong_variable1=StringVar()
    frame.destroy()
    frame = Frame(conic)
    a_var,b_var,c_var,d_var,e_var,f_var,ec_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    passw_var=StringVar()
    label1 = Label(frame,bg='white',text = "Line1: ax+by+c and Line2: dx+ey+f" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    f_label = Label(frame,bg='white', text = 'Enter f: ' ).grid(row=6,column=0)
    f_entry = Entry(frame,textvariable = f_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command=  submittwo_lines).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= posl).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submittwo_lines():
    global frame , a_var, b_var, c_var, d_var, e_var,passw_var,f_var, passw_var,name_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       f=float(f_var.get())
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,f]):
       wrong_variable1.set("Enter values")
    else:
       exp=(a*x+b*y+c)*(d*x+e*y+f)
       l1,l2=(a*x+b*y+c),(d*x+e*y+f)
       try:
          p=tuple(solve((l1,l2), (x, y)).values())
       except:
          p='No intersection point'
       if len(p)==1:
          p='Infinitely many points'
       exp= expand(exp)
       returnval=[("Conic:",conic),("Line1: ",l1),("Line2: ",l2),("Point Of Intersection:",p)]
       conictangnor(0,returnval)
       sys_exit()
       
def exp_exp_posl():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var, passw_var
    global wrong_variable1
    wrong_variable1=StringVar()    
    frame.destroy()
    frame = Frame(conic)    
    a_var,b_var,c_var,d_var,e_var,f_var,passw_var=StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar(),StringVar()
    label1 = Label(frame,bg='white',text = "ax\N{SUPERSCRIPT TWO} + 2bxy + cy\N{SUPERSCRIPT TWO} + 2dx + 2ey +f" ).grid(row=0,column=1)
    a_label = Label(frame,bg='white', text = 'Enter a: ' ).grid(row=1,column=0)
    a_entry = Entry(frame,textvariable = a_var ).grid(row=1,column=1)
    b_label = Label(frame,bg='white', text = 'Enter b: ' ).grid(row=2,column=0)
    b_entry = Entry(frame,textvariable = b_var ).grid(row=2,column=1)
    c_label = Label(frame,bg='white', text = 'Enter c: ' ).grid(row=3,column=0)
    c_entry = Entry(frame,textvariable = c_var ).grid(row=3,column=1)
    d_label = Label(frame,bg='white', text = 'Enter d: ' ).grid(row=4,column=0)
    d_entry = Entry(frame,textvariable = d_var ).grid(row=4,column=1)
    e_label = Label(frame,bg='white', text = 'Enter e: ' ).grid(row=5,column=0)
    e_entry = Entry(frame,textvariable = e_var ).grid(row=5,column=1)
    f_label = Label(frame,bg='white', text = 'Enter f: ' ).grid(row=6,column=0)
    f_entry = Entry(frame,textvariable = f_var ).grid(row=6,column=1)
    back_btn= Button(frame, text="OK",     width=30,command= submitexp_exp_posl).grid(row=8,column=0)
    sub_btn= Button(frame, text="Back",     width=30,command= posl).grid(row=8,column=1)
    wrong = Label(frame,bg='white',textvariable=wrong_variable1, font = ('calibre',10,'bold'),fg='red').grid(row=9,column=0,padx=10,pady=10)
    frame.pack(ipadx=2, ipady=2)
    frame.config(bg="white")

def submitexp_exp_posl():
    global frame , a_var, b_var, c_var, d_var, e_var, f_var,passw_var
    wrong_variable1.set("")
    try:
       a=float(a_var.get())
       b=float(b_var.get())
       c=float(c_var.get())
       d=float(d_var.get())
       e=float(e_var.get())
       f=float(f_var.get())
       
       delta=a*c*f+2*d*e*b-a*e**2-c*d**2-f*b**2
    except Exception as ex:
       wrong_variable1.set(ex)
    if ('' in [a,b,c,d,e,f]):
       wrong_variable1.set("Enter values")
    elif not((delta)==0 and (b**2>=a*c)):
       wrong_variable1.set("Not a pair of straight lines")
    else:
       exp=a*x**2 + 2*b*x*y + c*y**2 + 2*d*x + 2*e*y +f
       returnval=[("Conic:",conic)]
       conictangnor(0,returnval)
       sys_exit()
       
def conic_conic():

    global root1
    global conic
    global frame    
    root1=Toplevel()
    root1.title("Conic Sections")
    content = ttk.Frame(root1)
    conic=ttk.Frame(content, borderwidth=10, relief="ridge", width=500, height=300)
    frame=Frame(conic)
    conic.grid_propagate(False)
    root1.resizable(0, 0)
    content.grid(column=0, row=1, padx=30,pady=30)
    conic.grid(column=0, row=1)
    conic1()
    root1.mainloop()

root,eq_frame,graph=0,0,0
graph,op1,op2=0,0,0
v1,v2,v3,v4=0,0,0,0
equation_counter,last_counter=5,11
graph=0
details=dict()
d=dict()
rantup=0
wrong_variable=0
x = symbols('x')
y = symbols('y')
h = symbols('h')
k = symbols('k')
tannor=1

def plot_conic():
    global returnval,op2
    conic_conic()
    
def tangnor(j,args=[]):
    global tannor
    global wrong_variable
    wrong_variable.set("")
    if d[j].get()=="":
        wrong_variable.set("Enter equation "+str(j))
    else:
        if j not in details.keys():
            for widget in tannor.winfo_children():
                widget.destroy()
            f=d[j].get()
            tang=expand((x-h)*((idiff(sympify(f), y, x)).subs([(x, h),(y,k)]))-(y-k))
            nor=expand((y-k)*(idiff(sympify(f), y, x)).subs([(x, h),(y,k)])+(x-h))
            details[j]=[("Equation",f),("Derivative",idiff(sympify(f), y, x)),("Tangents",tang),("Normal",nor)]+(list(args[1::1]))
            tangnor(j)
        elif d[j].get()!=details[j][0][1]:
            for widget in tannor.winfo_children():
                widget.destroy()
            f=d[j].get()
            tang=expand((x-h)*((idiff(sympify(f), y, x)).subs([(x, h),(y,k)]))-(y-k))
            nor=expand((y-k)*(idiff(sympify(f), y, x)).subs([(x, h),(y,k)])+(x-h))
            details[j]=[("Equation",f),("Derivative",idiff(sympify(f), y, x)),("Tangents",tang),("Normal",nor)].extend(list(args[1::1]))
            tangnor(j)
        else:
            for widget in tannor.winfo_children():
                widget.destroy()
            for i in range(len(details[j])):
                ve=StringVar()
                ve.set(str(details[j][i][1]))
                el1 = Button(tannor, text = details[j][i][0], font=('calibre',10, 'bold'),command=lambda :  tangnor(j))
                ee1 = Entry(tannor, width=100, textvariable = ve, font=('calibre',10,'normal'))
                el1.grid(row=i,column=0,sticky='nsew')
                ee1.grid(row=i,column=1,sticky='nsew')

def conictangnor(j,args=[]):
        global tannor
        global wrong_variable
        wrong_variable.set("")
        if j not in d.keys():
            j=len(d)+1
            add1(args[0][1])
            f=d[j].get()
            tang=expand((x-h)*((idiff(sympify(f), y, x)).subs([(x, h),(y,k)]))-(y-k))
            nor=expand((y-k)*(idiff(sympify(f), y, x)).subs([(x, h),(y,k)])+(x-h))
            details[j]=[("Equation",f),("Derivative",idiff(sympify(f), y, x)),("Tangents",tang),("Normal",nor)]+(list(args[1::1]))
        elif d[j].get()!=details[j][0][1]:
            tangnor(j)
        else:
            for widget in tannor.winfo_children():
                widget.destroy()
            for i in range(len(details[j])):
                ve=StringVar()
                ve.set(details[j][i][1])
                el1 = Button(tannor, text = details[j][i][0], font=('calibre',10, 'bold'),command=lambda :  tangnor(j))
                ee1 = Entry(tannor, width=100, textvariable = ve, font=('calibre',10,'normal'))
                el1.grid(row=i,column=0,sticky='nsew')
                ee1.grid(row=i,column=1,sticky='nsew')
                
def plot_graph():
    wrong_variable.set("")
    global d, rantup
    global graph
    mpl.rcParams['lines.color'] = 'k'
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['k'])
    for widget in graph.winfo_children():
        widget.destroy()
    fig = Figure(figsize = (5, 5),dpi = 100)
    plot1 = fig.add_subplot(111)
    up,do=-100,100
    try:
       ran=tuple(map(float, rantup.get().split(',')))
    except Exception as e:
       wrong_variable.set(e)
    if (not ran):
       wrong_variable.set("Enter values")    
    elif len(ran)!=2:
       wrong_variable.set("Enter 2 numeric values for range")
    else:
        up,do=ran
    
    x = linspace(up,do, 2000)
    y = linspace(up,do, 2000)
    x, y = meshgrid(x, y)

    def axes():
        plot1.axhline(0, alpha=.5)
        plot1.axvline(0, alpha=.5)
        
    axes()
    for i in d:
        j=(d[i].get())
        if not j:
            continue
        plot1.contour(x, y, eval(j), [0], colors='k')
        plot1.axis('equal')
    canvas = FigureCanvasTkAgg(fig,master = graph)
    canvas.draw()
    canvas.get_tk_widget().pack()
    toolbar = NavigationToolbar2Tk(canvas,graph)
    toolbar.update()
    canvas.get_tk_widget().pack(fill=BOTH, expand=1)
    
def add1(conicname=0):
    global root,eq_frame
    global op1,d
    global equation_counter
    global last_counter
    d[equation_counter]=StringVar()
    if conicname!=0:
        d[equation_counter].set(str(conicname))
    if conicname!=0:
        counter=([equation_counter,'f'].copy())[0]
        Button(eq_frame, text = 'Equation '+str(equation_counter), font=('calibre',10, 'bold'),command=lambda :  conictangnor(counter)).grid(row=equation_counter,column=0,sticky='nsew')
    else:
        counter=([equation_counter,'f'].copy())[0]
        Button(eq_frame, text = 'Equation '+str(equation_counter), font=('calibre',10, 'bold'),command=lambda :  tangnor(counter)).grid(row=equation_counter,column=0,sticky='nsew')
    Entry(eq_frame, width=100, textvariable = d[equation_counter] , font=('calibre',10,'normal')).grid(row=equation_counter,column=1,sticky='nsew')
    op1.rowconfigure(equation_counter, weight=0)
    op1.rowconfigure(equation_counter+1, weight=1)
    equation_counter+=1

    
def main_page():
    global equation_counter, wrong_variable,rantup
    global root,eq_frame,graph
    global graph,op1,op2
    global d,tannor
    root = Tk()
    root.title("Graphing Calculator v1.0.0.0")
    root.state('zoomed')
    root.resizable(0, 0)
    wrong_variable=StringVar()
    wrong_variable.set("")
    rantup=StringVar()
    rantup.set('-100,100')
    content = ttk.Frame(root, padding=(3,3,12,12))
    graph = ttk.Frame(content, borderwidth=5, relief="ridge", width=200, height=100)
    op1 = ttk.Frame(content, borderwidth=5, relief="ridge", width=50, height=50)
    sf=ScrolledFrame(op1,height=50,width=100)
    sf.bind_arrow_keys(op1)
    sf.bind_scroll_wheel(op1)
    eq_frame = sf.display_widget(ttk.Frame)
    ran = Button(op1, text = 'Range', font=('calibre',10, 'bold')).grid(column=0,row=2,sticky='nsew')
    ranen = Entry(op1, width=15, textvariable=rantup, font=('calibre',10,'normal')).grid(column=1,row=2,sticky='nsew')
    wrong = Label(op1,textvariable=wrong_variable, font = ('calibre',10,'bold'),fg='red').grid(row=3,column=0,padx=10,pady=10,sticky='nsew')
    ad1 = ttk.Button(op1, text="Add",command=lambda :  add1())
    ad2 = ttk.Button(op1, text="Add Conic Section",command=lambda :  plot_conic())
    plot1 = ttk.Button(op1, text="Plot",command=lambda :  plot_graph())
    op2 = ttk.Frame(content, borderwidth=5, relief="ridge", width=50, height=50)
    sf2 = ScrolledFrame(op2,height=50,width=100)
    sf2.bind_arrow_keys(op2)
    sf2.bind_scroll_wheel(op2)
    tannor = sf2.display_widget(ttk.Frame)
    n = StringVar()
    d[1]=StringVar()
    d[2]=StringVar()
    d[3]=StringVar()
    d[4]=StringVar()
    el1 = Button(eq_frame, text = 'Equation 1', font=('calibre',10, 'bold'),command=lambda :  tangnor(1))
    ee1 = Entry(eq_frame, width=100, textvariable = d[1], font=('calibre',10,'normal'))
    el2 = Button(eq_frame, text = 'Equation 2', font=('calibre',10, 'bold'),command=lambda :  tangnor(2))
    ee2 = Entry(eq_frame, width=100, textvariable = d[2], font=('calibre',10,'normal'))
    el3 = Button(eq_frame, text = 'Equation 3', font=('calibre',10, 'bold'),command=lambda :  tangnor(3))
    ee3 = Entry(eq_frame, width=100, textvariable = d[3], font=('calibre',10,'normal'))
    el4 = Button(eq_frame, text = 'Equation 4', font=('calibre',10, 'bold'),command=lambda :  tangnor(4))
    ee4 = Entry(eq_frame, width=100, textvariable = d[4], font=('calibre',10,'normal'))
    Label(op1, text= 'Equations', font=('calibre',15, 'bold')).grid(row=0,column=0)
    Label(op2, text= 'Tangents Normals', font=('calibre',15, 'bold')).grid(row=0,column=0)
    el1.grid(row=1,column=0,sticky='nsew')
    ee1.grid(row=1,column=1,sticky='nsew')
    el2.grid(row=2,column=0,sticky='nsew')
    ee2.grid(row=2,column=1,sticky='nsew')
    el3.grid(row=3,column=0,sticky='nsew')
    ee3.grid(row=3,column=1,sticky='nsew')
    el4.grid(row=4,column=0,sticky='nsew')
    ee4.grid(row=4,column=1,sticky='nsew')
    ad1.grid(row=110,column=0,sticky='nsew')
    ad2.grid(row=110,column=1,sticky='nsew')
    plot1.grid(row=110,column=2,sticky='nsew')    
    content.grid(column=0, row=0,sticky='nsew')
    graph.grid(column=0, row=0, columnspan=2, rowspan=2,sticky='nsew')
    op1.grid(column=3, row=0, columnspan=2,rowspan=1, padx=5, pady=5,sticky='nsew')
    sf.grid(column=0,row=1,columnspan=3,sticky='nsew')
    op2.grid(column=3, row=1, columnspan=2,rowspan=1, pady=5, padx=5,sticky='nsew')
    sf2.grid(column=0,row=1,columnspan=3,rowspan=3,sticky='nsew')
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    content.columnconfigure(0, weight=10)
    content.columnconfigure(3, weight=1)
    content.rowconfigure(0, weight=3)
    content.rowconfigure(1, weight=3)
    op1.rowconfigure(5, weight=1)
    op1.rowconfigure(1, weight=1)
    op1.columnconfigure(0,weight=1)
    op1.columnconfigure(1,weight=2)
    op2.rowconfigure(5, weight=1)
    op2.rowconfigure(1, weight=1)
    op2.columnconfigure(0,weight=1)
    op2.columnconfigure(1,weight=2)
    op2.rowconfigure(2,weight=6)
    root.mainloop() 
