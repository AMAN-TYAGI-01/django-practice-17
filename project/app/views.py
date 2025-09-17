from django.shortcuts import render
from .models import Practice

# Create your views here.
def home(request):
    return render(request,'home.html')

# def dashboard(request):
#     return render(request,'dashboard.html')


# def registration(request):
#     if request.method =="POST":
#         n=request.POST.get('name')
#         c=request.POST.get('contact')
#         e=request.POST.get('email')
#         p=request.POST.get('password')
#         cp=request.POST.get('cpassword')

#         print(n,c,e,p,cp)

#     # email ke liye
#         data=Practice.objects.filter(pra_email=e)
#         if data:
#             msg1='email is alredy exits'
#             return render(request,'registration.html',{'msg1':msg1})
        
#         else:
#             if p==cp:
#                 Practice.objects.create(pra_name=n,pra_contact=c,pra_email=e,pra_password=p)
#                 msg2='registration done'
#                 return render(request,'login.html',{'msg2':msg2})
#             else:
#                 msg3='password and confirm password does not match'
#                 return render(request,'registration.html')
    

#     return render(request,'registration.html')


# def login(request):
#     if request.method=="POST":
#         email1=request.POST.get('email')
#         psw=request.POST.get('password')

#         user=Practice.objects.filter(pra_email=email1)
#         if user:
#             data1=Practice.objects.get(pra_email=email1)
#             psw2=data1.pra_password
#             if psw==psw2:
#                 msg4='login successfully done'
#                 userdata={
#                         "name":data1.pra_name,
#                         "email":data1.pra_email,
#                         "contact":data1.pra_contact,
#                         "password":data1.pra_password}
#                 return render(request,'dashboard.html',{'userdata':userdata,'msg4':msg4})
#             else:
#                 pswmsg='wrong password'
#                 return render(request,'login.html',{'pswmsg':pswmsg})
#         else:
#             pswmsg1='email is not valid & registered'
#             return render(request,'dashboard.html',{'pswmsg1':pswmsg1})
           
#     return render(request,'login.html')

def registration(request):
    if request.method=="POST":
        n=request.POST.get('name')
        c=request.POST.get('contact')
        e=request.POST.get('email')
        p=request.POST.get('password')
        cp=request.POST.get('cpassword')
        print(n,c,e,p,cp)

        data=Practice.objects.filter(pra_email=e)
        if data:
            msg1='email is alredy exits'
            return render(request,'registration.html',{'msg1':msg1})
        
        else:
            if p==cp:
                Practice.objects.create(pra_name=n,pra_contact=c,pra_email=e,pra_password=p)
                msg2='registration done'
                return render(request,'login.html')
            else:
                msg3='password &cpassword not match'
                return render(request,'registration.html',{'msg3':msg3})
            
    return render(request,'registration.html')


def login(request):
    if request.method=="POST":
        email1=request.POST.get('email')
        psw=request.POST.get('password')

        user=Practice.objects.filter(pra_email=email1)
        if user:
            data1=Practice.objects.get(pra_email=email1)
            psw1=data1.pra_password
            
            if psw==psw1:
                pswmsg='login successfully'
                userdata={
                    'id':data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "contact":data1.pra_contact
                }
                return render(request,'dashboard.html',{'userdata':userdata,'pswmsg':pswmsg})
            else:
                msg9='password not match'
                return render(request,'login.html',{'msg9':msg9})
            
        else:
            msg10='email not registred'
            return render(request,'login.html',{'msg10':msg10})

    return render(request,'login.html')



def dashboard(request,pk):
    data1=Practice.objects.get(id=pk)
    userdata={
            'id':data1.id,
            "name":data1.pra_name,
            "email":data1.pra_email,
            "contact":data1.pra_contact
            }
    return render(request,'dashboard.html',{'userdata':userdata})


def home1(request,pk):
    data1=Practice.objects.get(id=pk)
    userdata={
            'id':data1.id,
            "name":data1.pra_name,
            "email":data1.pra_email,
            "contact":data1.pra_contact
            }
    return render(request,'home.html',{'userdata':userdata})


def showall(request,pk):
    all_data=Practice.objects.all()
    data1=Practice.objects.get(id=pk)
    userdata={
            'id':data1.id,
            "name":data1.pra_name,
            "email":data1.pra_email,
            "contact":data1.pra_contact
            }
    return render(request,'showall.html',{'userdata':userdata,'all_data':all_data})


def firstfive(request,pk):
    firstfive=Practice.objects.order_by('id')[5]
    data1=Practice.objects.get(id=pk)
    userdata={
            'id':data1.id,
            "name":data1.pra_name,
            "email":data1.pra_email,
            "contact":data1.pra_contact
            }
    
    return render(request,'showall.html',{'userdata':userdata,'all_data':firstfive,'firstfive':firstfive})



