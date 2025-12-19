#from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import requests
from django.shortcuts  import render
from sliderpanel.models import SliderPanel
from contactdetail.models import Contactform
from django.core.mail import send_mail
from courses.models import Course
from events.models import Event
from team.models import TeamMember

#def hello_message(request):

    # data={
    #     'title': 'home',
       
    # 'classlist':['BCA', 'BTECH CS/AI', 'DIPLOMA'],
    #  'student_details': [
    #         {'NAME': 'VIKAS','MOBILE': 124569870},
    #         {'NAME': 'ANKIT','MOBILE': 7894561230},
    #         {'NAME':'ANAJALI','MOBILE': 1478523690},
    #     ]
    
#def home(request):
   
    #return render(request,"index.html"
                  #,alldata, {
        #'courses': courses,
        #'events': events,
        #'team': team}
    #)
def home(request):
    courses = Course.objects.all()
    events = Event.objects.all()
    team = TeamMember.objects.all()
       
    #data=SliderPanel.objects.all()
    #alldata={
            #'data':data
    #}

    return render(request, 'index.html', {'courses': courses,'events': events,'team': team})

def about_page(request):
    return render(request,'about.html')

def blog_page(request):
    return render(request,'blog.html')

def event_page(request):
    return render(request,'event.html')

def single_page(request):
    return render(request,'single.html')

def team_page(request):
    return render(request,'team.html')

def donate_page(request):
    return render(request,'donate.html')


def volunteer_page(request):
    return render(request,'volunteer.html')


def service_page(request):
    return render(request,'service.html')

def community_page(request):
    return render(request,"community.html")

def causes_page(request):
    return render(request,'causes.html')


def contact_page(request):
    msg = ''
    
    if request.method == 'POST':
        username = request.POST.get('username')
        usermail = request.POST.get('usermail')
        options = request.POST.get('options')

        allData = Contactform(username=username, usermail=usermail, options=options)
        allData.save()
        msg = 'Form submitted! '

        subject = "Thank You for Contacting Us"
        message = f"""
        Dear {username},

        Thank you for reaching out to us.
        We have received the following details:

        Email: {usermail}
        Purpose: {options}

        Our team will get back to you soon.

        Best Regards,
        HELPZ Recharity Support Team
        """

        send_mail(subject, message, "pragyagandhi2005@gmail.com", [usermail])

        admin_subject = f"New Contact Form Submission from {username}"
        admin_message = f"""
         NEW CONTACT FORM ENTRY

        Name: {username}
        Email: {usermail}
        Purpose: {options}
        """

        send_mail(admin_subject, admin_message, "pragyagandhi2005@gmail.com",
                  ["nileshrathore1522@gmail.com"])

    return render(request, 'contact.html', {'msg': msg})


def coinbase_currencies(request):
    url = "https://api.coinbase.com/v2/currencies"
    currencies = []
    error = None

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        currencies = data.get("data", [])
    except Exception as e:
        error = str(e)

    return render(request, "print_json.html", {
        "currencies": currencies,
        "error": error,
    })