from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Record

# Custom Signup Form - Simplified
class SignUpForm(UserCreationForm):
	class Meta:
		model = User
		fields = ('username', 'password1', 'password2')
        
	def __init__(self, *args, **kwargs):
		super(SignUpForm, self).__init__(*args, **kwargs)
		# Add Bootstrap classes to all fields and remove help text
		self.fields['username'].widget.attrs['class'] = 'form-control'
		self.fields['username'].widget.attrs['placeholder'] = 'Username'
		self.fields['username'].help_text = ''
		self.fields['password1'].widget.attrs['class'] = 'form-control'
		self.fields['password1'].widget.attrs['placeholder'] = 'Password'
		self.fields['password1'].help_text = ''
		self.fields['password2'].widget.attrs['class'] = 'form-control'
		self.fields['password2'].widget.attrs['placeholder'] = 'Confirm Password'
		self.fields['password2'].help_text = ''

# Add Record Form
class AddRecordForm(forms.ModelForm):
	class Meta:
		model = Record
		fields = '__all__'
		exclude = ('created_at',) 
        
	first_name = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"First Name"}))
	last_name = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Last Name"}))
	email = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Email"}))
	phone = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Phone"}))
	address = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Address"}))
	city = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"City"}))
	state = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"State"}))
	zipcode = forms.CharField(required=True, widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Zipcode"}))
