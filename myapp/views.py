from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth, messages
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.conf import settings
from django.db import models
from .models import Comment, Post, LoginDetail

# Create your views here.
def index(request):
    posts = Post.objects.all().order_by("-id")
    top_posts = Post.objects.all().order_by("-likes")
    recent_posts = Post.objects.all().order_by("-id")
    
    return render(request,"index.html",{
        'posts': posts,
        'top_posts': top_posts,
        'recent_posts': recent_posts,
        'user':request.user,
        'media_url':settings.MEDIA_URL
    })


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if not username or not email or not password or not password2:
            messages.error(request, 'All fields are required.')
            return redirect('signup')

        if password != password2:
            messages.error(request, 'Passwords do not match.')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        LoginDetail.objects.create(user=user, username=username, email=email)
        messages.success(request, 'Account created successfully. Please login.')
        return redirect('signin')

    return render(request, 'signup.html')

def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Username and password are required.')
            return redirect('signin')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth.login(request, user)
            LoginDetail.objects.update_or_create(
                user=user,
                defaults={
                    'username': user.username,
                    'email': user.email,
                    'last_login_at': timezone.now(),
                }
            )
            return redirect('index')

        messages.error(request, 'Username or password is incorrect.')
        return redirect('signin')

    return render(request, 'signin.html')


def logout_view(request):
    auth.logout(request)
    return redirect('index')


def search(request):
    query = request.GET.get('q', '')
    posts = Post.objects.filter(
        models.Q(postname__icontains=query) | 
        models.Q(content__icontains=query)
    ).distinct()
    return render(request, 'search.html', {
        'posts': posts,
        'query': query,
        'media_url': settings.MEDIA_URL
    })

def blog(request):
    return render(request,"blog.html",{
            'posts':Post.objects.all().order_by("-id"),
            'top_posts':Post.objects.all().order_by("-likes"),
            'recent_posts':Post.objects.all().order_by("-id"),
            'user':request.user,
            'media_url':settings.MEDIA_URL
        })
    
def create(request):
    if request.method == 'POST':
        try:
            postname = request.POST.get('postname')
            content = request.POST.get('content')
            image = request.FILES.get('image')
            
            post = Post(postname=postname, content=content, image=image, user=request.user)
            post.save()
        except Exception as e:
            print("Error:", e)
        return redirect('index')
    else:
        return render(request, "create.html", {})
    
def profile(request,id):
    user = User.objects.get(id=id)
    user_posts = Post.objects.filter(user=user)
    total_posts = user_posts.count()
    total_likes = sum(post.likes for post in user_posts if post.likes)
    total_views = sum(post.view_count for post in user_posts)
    total_comments = Comment.objects.filter(post__user=user).count()
    
    return render(request,'profile.html',{
        'user':user,
        'posts':user_posts,
        'media_url':settings.MEDIA_URL,
        'total_posts': total_posts,
        'total_likes': total_likes,
        'total_views': total_views,
        'total_comments': total_comments,
    })
    
    
def profileedit(request,id):
    if request.method == 'POST':
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        email = request.POST['email']
    
        user = User.objects.get(id=id)
        user.first_name = firstname
        user.email = email
        user.last_name = lastname
        user.save()
        return profile(request,id)
    return render(request,"profileedit.html",{
        'user':User.objects.get(id=id),
    })
    
def increaselikes(request,id):
    if request.method == 'POST':
        post = Post.objects.get(id=id)
        post.likes += 1
        post.save() 
    return redirect("index")


def post(request,id):
    post = Post.objects.get(id=id)
    
    # Increment view count
    post.view_count += 1
    post.save()
    
    # Generate Table of Contents
    toc = []
    lines = post.content.split('\n')
    for line in lines:
        if line.strip().startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            text = line.strip('#').strip()
            toc_id = text.lower().replace(' ', '-').replace('[^a-zA-Z0-9\-]', '')
            toc.append({'id': toc_id, 'text': text, 'level': level})
    
    return render(request,"post-details.html",{
        "user":request.user,
        'post':Post.objects.get(id=id),
        'recent_posts':Post.objects.all().order_by("-id"),
        'media_url':settings.MEDIA_URL,
        'comments':Comment.objects.filter(post_id = post.id),
        'total_comments': len(Comment.objects.filter(post_id = post.id)),
        'toc': toc
    })
    
def savecomment(request,id):
    post = Post.objects.get(id=id)
    if request.method == 'POST':
        content = request.POST['message']
        Comment(post_id = post.id,user_id = request.user.id, content = content).save()
        return redirect("index")
    
def deletecomment(request,id):
    comment = Comment.objects.get(id=id)
    postid = comment.post.id
    comment.delete()
    return post(request,postid)
    
def editpost(request,id):
    post = Post.objects.get(id=id)
    if request.method == 'POST':
        try:
            postname = request.POST.get('postname')
            content = request.POST.get('content')
            
            post.postname = postname
            post.content = content
            post.save()
        except Exception as e:
            print("Error:", e)
        return profile(request,request.user.id)
    
    return render(request,"postedit.html",{
        'post': post,
    })
    
def deletepost(request,id):
    Post.objects.get(id=id).delete()
    return profile(request,request.user.id)


def contact_us(request):
    context={}
    if request.method == 'POST':
        name=request.POST.get('name')    
        email=request.POST.get('email')  
        subject=request.POST.get('subject')  
        message=request.POST.get('message')  

        obj = Contact(name=name,email=email,subject=subject,message=message)
        obj.save()
        context['message']=f"Dear {name}, Thanks for your time!"

    return render(request,"contact.html")
