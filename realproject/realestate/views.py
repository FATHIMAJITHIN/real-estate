from django.shortcuts import render,redirect
from .forms import PropertyForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.http  import HttpResponse
from .models import Property



# Create your views here.
def home(request):
    
    return render(request, 'home.html')


def property_detail(request):
    data=Property.objects.all()
   
    return render (request ,'pro.html',{'info':data})

def  create_property(request):
    if request.method == 'POST':
        pf=PropertyForm(request.POST,request.FILES)
        if pf.is_valid():
            pf.save()     # Assign agent to property before saving
    
            return redirect('property_detail')  # Replace with your view name
        else:
            return HttpResponse("invalidform")
         
    f=PropertyForm()
    return render(request, 'add.html',{'form':f} )

def property1 (request):
   
   return render (request,'p1.html')

def property2 (request):
   
   return render (request,'p2.html')
def property3 (request):
   
   return render (request,'p3.html')
def property4(request):
   
   return render (request,'p4.html')
def property5 (request):
   
   return render (request,'p5.html')
def property6 (request):
   
   return render (request,'p6.html')
def property7 (request):
   
   return render (request,'p7.html')
def property8(request):
   
   return render (request,'p8.html')
def property9 (request):
   
   return render (request,'p9.html')
def property10 (request):

   return render (request,'p10.html')
def property11 (request):

   return render (request,'p11.html')
def property12 (request):

   return render (request,'p12.html')
def property13 (request):

   return render (request,'p13.html')
def property14 (request):

   return render (request,'p14.html')
def property15 (request):

   return render (request,'p15.html')
def property16 (request):

   return render (request,'p16.html')
def property17 (request):

   return render (request,'p17.html')  
def about (request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')

def signup(request):
    if request.method=='POST':
        username=request.POST['uname']
        password=request.POST['pswd']
        first=request.POST['fname']
        last=request.POST['lname']
        em=request.POST['email']
        myuser=User.objects.create_user(username=username,password=password,email=em)
        myuser.first_name=first
        myuser.last_name=last
        myuser.save()
        
    return render(request,'signup.html')
def signin(request):
    if request .method == 'POST':
        uname=request.POST['uname']
        password=request.POST['pswd']
        red=authenticate(username=uname,password=password)
        if red is not None:
          login (request,red)
        return redirect( 'page')
    return render(request,'signin.html')

def page(request):
    return render(request,'page.html')
def file(request):
   return render (request,'file.html')
def search(request):
   Q=request.POST.get('location')
   h= Property.objects.filter(location__icontains=Q)
   return render(request,'pro.html',{'info': h})
def delete_property(request, pro_id):
   p = Property.objects.get(id=pro_id)
   p.delete()
   return redirect('property_detail')
def edit(request, pro_id):
    property_instance = Property.objects.get(id=pro_id)
    form = PropertyForm(request.POST or None, request.FILES or None, instance=property_instance)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('property_detail')  # Replace with your actual redirect target (like property detail)

    return render(request, 'add.html', {'form': form})
