from django.shortcuts import render,redirect,get_object_or_404
from .models import Tweet
from .forms import Tweetform
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.
@login_required
def tweet_list(request):
    tweets = Tweet.objects.all().order_by('-created_at')
    
    context = {
        'tweets' : tweets
    }
    return render(request, 'tweet_list.html',context )
  
@login_required
def tweet_create(request):
    if request.method == 'POST':
        form = Tweetform(request.POST,request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            if request.user.is_authenticated:
                tweet.user= request.user
            form.save()
            return redirect('tweet_list')
    else:
        form =Tweetform()

    context = {
        'form' :form
    }    
         
    return render(request, 'tweet_form.html',context)  

@login_required
def tweet_edit(request,tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user = request.user)
    if request.method == 'POST':
        form = Tweetform(request.POST,request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            # tweet.user = request.user
            form.save()
            return redirect('tweet_list')
    else:
        form = Tweetform(instance=tweet)

    context = {
        'form' :form
    }    
    return render(request, 'tweet_form.html',context)  




@login_required
def tweet_delete(request,tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user = request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request, 'tweet_delete.html',{'tweet' : tweet})



def register_view(request):
    if request.method == 'POST':
       first_name = request.POST.get('first_name')
       last_name = request.POST.get('last_name')
       username = request.POST.get('username')
       password = request.POST.get('password')

       user = User.objects.filter(username=username)
       

       if user.exists(): # user is exist the return redirec to the register page
          return redirect('register')

       user = User.objects.create(
          first_name = first_name,
          last_name = last_name,
          username = username,
         #  password enscrypt kraycha ahy  tr diect pass tkn tr ithe pass dakvn nahi krn string aste password hume password ko ensycipyrt karke save karna hota hai
       )

       user.set_password(password)
       user.save()
       return redirect('register')

    return render(request,'registration/register.html')







def login_view(request):
    
    if request.method == 'POST':
       username =request.POST.get('username')
       password =request.POST.get('password')

       if not User.objects.filter(username=username).exists():
          return redirect('login')
       
       user = authenticate(username=username, password =password)

       if user is None:
          return redirect('login')
       
       else:
          login(request,user)
          return redirect('tweet_list')
            
          

    return render(request,'registration/login.html') 

def logout_view(request):
    logout(request)
    return redirect('login')   # or 'tweet_list'