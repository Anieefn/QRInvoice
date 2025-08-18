from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import  authenticate
from .models import QRCodeEntry,Order
from .qrmaker import generate_qr_from_data
from .emailSender import send_qr_email
# Create your views here.
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            return render(request, 'qr/home.html',{'userid':user.id})
        else:
            error_message = "Invalid username or password"
            return render(request, 'qr/test.html', {'error_message': error_message})
    return render(request, 'qr/test.html')

def signup(request):
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            user = User(username=username,email=email,password=password)
            user.save()
            if user:
                return render(request,'qr/test.html')
        except Exception as e:
            print(e)
            error_message="please tr again to signup"
            return render(request,'qr/signup.html',{error_message:error_message})
    return render(request,'qr/signup.html')


def submit_form(request, userid):
    if request.method == "POST":
        data = {
            "Customer_Name": request.POST.get("customer_name"),
            "Quantity": request.POST.get("quantity"),
            "Total_Price": request.POST.get("total_price"),
            "Discount": request.POST.get("discount"),
            "GST": request.POST.get("gst"),
        }
       
        user_email = request.POST.get("email")
        entry = QRCodeEntry.objects.create(user_id=userid)

        # Generate QR and link to entry
        generate_qr_from_data(data, entry)
        order = Order.objects.create(
        customer_name=data["Customer_Name"],
        quantity=data["Quantity"],
        total_price=data["Total_Price"],
        discount=data["Discount"],
        gst=data["GST"]
        )
        # ✅ Send email with QR
        send_qr_email(user_email, entry, data)

        return render(request, 'qr/home.html', {
            'userid': userid,
            'qr_url': entry.img_link.url
        })
    return render(request, 'qr/home.html', {'userid': userid})

def store(request,userid):
    posts = Order.objects.all()
    return render(request, 'qr/store.html',{"posts":posts, "userid":userid})

def logout(request):
    return render(request,'qr/test.html')

