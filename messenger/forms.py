from django import forms

class RegisterForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100)
    email = forms.EmailField(label="Email")

class MessageForm(forms.Form):
    message = forms.CharField(
        label="Your Message",
        widget=forms.Textarea(attrs={'class': 'form-control','rows': 3,'placeholder': 'Type your message...'})
    )