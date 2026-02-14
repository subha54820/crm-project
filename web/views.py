from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import AddRecordForm, SignUpForm
from .models import Record

def home(request):
	if request.user.is_authenticated:
		records = Record.objects.all().order_by('-created_at')
		return render(request, 'web/home.html', {'records': records})
	else:
		return render(request, 'web/home.html', {})

def login_user(request):
	if request.method == 'POST':
		user_name = request.POST['username']
		pass_word = request.POST['password']
		user = authenticate(request, username=user_name, password=pass_word)
		if user is not None:
			login(request, user)
			messages.success(request, "You have been logged in!")
			return redirect('home')
		else:
			messages.error(request, "There was an error logging in. Please try again...")
			return redirect('login')
	return render(request, 'web/login.html', {})

def logout_user(request):
	logout(request)
	messages.success(request, "You have been logged out...")
	return redirect('home')

def signup(request):
	if request.method == 'POST':
		form = SignUpForm(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request, "You have successfully signed up!")
			return redirect('login')
		# If form is not valid, it will be passed to template with errors
	else:
		form = SignUpForm()
	return render(request, 'web/signup.html', {'form': form})

def add_record(request):
	if request.method == 'POST':
		form = AddRecordForm(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request, "Record Has Been Added!")
			return redirect('home')
	else:
		form = AddRecordForm()
	return render(request, 'web/add_record.html', {'form': form})
