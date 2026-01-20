from django.shortcuts import render,redirect
from django.views import View
from accound.forms import*
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth import login,logout,authenticate
from accound.forms import Loginform



# Create your views here.
def send_otp(User_instance):
    User_instance.generate_otp()
    send_mail(
        subject="DJANGO APP AUTHENTICATION _ OTP",
        message=f"Your genarated OTP is: {User_instance.otp}",
        from_email="vishnuprasadmp04@gmail.com",
        recipient_list=[User_instance.email],
        fail_silently=True

    )



class SignUpView(View):
    def get(self,request):
        form=UserForm()
        return render(request,"signup.html",{"form":form})
    def post(self,request):
        form_data=UserForm(data=request.POST)
        if form_data.is_valid():
            user=form_data.save(commit=False)
            user.is_active=False
            user.save()

            send_otp(user)
            # user.save()
            return redirect('OTP')
        return render(request,"signup.html",{"form":form_data})
class VerifyOtpView(View):
    def get(self,request,**kwargs):
        return render(request,"otp_varification.html")
    def post(self,request):
        otpval=request.POST.get('otpnum')
        try:
            user_instance=User.objects.get(otp=otpval)
            user_instance.is_verified=True
            user_instance.is_active=True
            user_instance.otp=None
            user_instance.save()
            messages.success(request,"USER CREATION SUCCESSFULL")
            return redirect('LOGIN')
        
        except:
            messages.danger(request,"Enter valid otp!!!!!!")
            return redirect('OTP')
        
class LoginView(View):
    def get(self,request):
        form=Loginform()
        return render(request,"login.html",{"form":form})
    def post(self,request):
        form_data=Loginform(data=request.POST)
        if form_data.is_valid():
            username=form_data.cleaned_data.get('username')
            password=form_data.cleaned_data.get('password')
            user=authenticate(request,username=username,password=password)
            if user:
                login(request,user)
                messages.success(request,"Login successfully")
                return redirect('HOME')
            else:
                messages.warning(request,"invallid email or password")
                return redirect('LOGIN')
        messages.error(request,"invallid input")
        return render (request,"login.html",{"form":form_data})

       
class HomeView(View):
    def get(self,request):
        return render(request,"home.html")
    
class profileView(View):
    def get(self,request,**kwargs):
        form=ProfileForm(instance=request.user.userprofile)
        return render(request,"profile.html",{"form":form})
    def post(self,request,*args,**kwargs):
        form_data=ProfileForm(data=request.POST,files=request.FILES,instance=request.user.userprofile)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Profile updated!!!")
            return redirect('HOME')
        return render(request,"profile.html",{"form":form_data})

class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('LOGIN')