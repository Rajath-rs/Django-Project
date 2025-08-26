from django.shortcuts import render, HttpResponse, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from datetime import datetime
from home.models import Contact
# Create your views here.
def index(request):
    context={
        "variable1":"this is sent",
        "variable2":"this has sent"
    }
    return render(request, 'index.html')
#     return HttpResponse("Hello, world. You're at the home index.")

def about(request):
    return render(request, 'about.html')
    # return HttpResponse("Hello, world. You're at the about page.")

def services(request):
    return render(request, 'services.html')
    # return HttpResponse("Hello, world. You're at the services page.")

@csrf_protect
def contact(request):
    if request.method == 'POST':
        # Get form data
        first_name = request.POST.get('firstName')
        last_name = request.POST.get('lastName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Basic validation
        if not all([first_name, last_name, email, subject, message]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'contact.html')
        
        try:
            # Save to database with correct field names
            contact_message = Contact(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone if phone else '',
                subject=subject,
                message=message
            )
            contact_message.save()
            
            # Success message
            messages.success(request, f'Thank you {first_name}! Your message has been sent successfully. We will get back to you soon.')
            
        except Exception as e:
            # Error handling
            messages.error(request, 'Sorry, there was an error sending your message. Please try again.')
            print(f"Error saving contact: {e}")  # For debugging
        
        # Redirect to the same page to prevent form resubmission
        return redirect('contact')
    
    # For GET requests, just render the contact page
    return render(request, 'contact.html')
    # return HttpResponse("Hello, world. You're at the contact page.")