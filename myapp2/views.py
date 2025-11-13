
from django.shortcuts import render,redirect
from . models import Movie_info
from . forms import Movieform
from django.contrib.auth.models import User # to include django inbuilt user model 
from django.contrib.auth import authenticate,login,logout # used in login to check the user is exist 
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url='/login/')# if not logged in it goes to pah of login/ in urls.py
def create(request):
    if request.POST:
        frm=Movieform(request.POST,request.FILES)
        if frm.is_valid():
            frm.save()
            return redirect('list')
    else:
            frm=Movieform()
        # title=request.POST.get('title')
        # year=request.POST.get('year')
        # summary=request.POST.get('summary')
        # movie_obj=Movie_info(title=title,year=year,summary=summary)
        # movie_obj.save()
    return render(request, 'create.html',{'frm':frm})
@login_required(login_url='/login/')
def edit(request,pk):
    edit_item=Movie_info.objects.get(pk=pk)
    if request.POST:
         frm=Movieform(request.POST,instance=edit_item)
         if frm.is_valid():
              frm.save()
              return redirect('list')
    else:
        frm=Movieform(instance=edit_item)
    return render(request, 'create.html',{'frm':frm})
@login_required(login_url='/login/')
def delete(request,pk):
    instance=Movie_info.objects.get(pk=pk)
    instance.delete()
    movie_details=Movie_info.objects.all()
    return render(request,'list.html',{'movies':movie_details})

@login_required(login_url='/login/')
def list(request):
    movie_details=Movie_info.objects.all()
    return render(request,'list.html',{'movies':movie_details})

def signup(request):
     user=None
     error_message=None
     if request.POST:
          username=request.POST['username']
          password=request.POST['password']
          try:
              user=User.objects.create_user(username=username,password=password)
              return redirect('login')
          except Exception as e:
               error_message=str(e)         
     return render(request,'user.html',{'user':user,'error_message':error_message})

def login_fun(request):
     error_message=None
     if request.POST:
          username=request.POST['username']
          password=request.POST['password']
          user=authenticate(username=username,password=password)
          if user:
               login(request,user)
               return redirect('list')
          else:
               error_message='invalid credentials'
     return render(request,'login.html',{'error_message':error_message})
@login_required(login_url='/login/')
def logout_fun(request):
     logout(request)
     return redirect('login')