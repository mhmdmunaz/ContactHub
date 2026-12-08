from django.shortcuts import render,redirect,get_object_or_404
from .models import Register,Contact
# Create your views here.
def home(request):
    return render(request,'homepage.html')

def calls(request):
    if request.method == 'POST':
        name=request.POST['name']
        username=request.POST['username']
        password=request.POST['password']
        s=Register.objects.create(name=name,username=username,password=password)
        s.save()
        return redirect('login_user')
    return render(request,'registration.html')

def interface(request):

    return render(request,'interface.html')

def login_user(request):
    if request.session.get('username'):
        return redirect('interface')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = Register.objects.get(
                username=username,
                password=password
            )

            request.session['username'] = user.username
            return redirect('interface')

        except Register.DoesNotExist:
            return render(request, 'login_user.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login_user.html')


def logout_user(request):
    if request.session:
       request.session.flush()
    return redirect("home")

def newpage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phonenumber = request.POST.get('phonenumber')
        address = request.POST.get('address')
        profilephoto = request.FILES.get('profilephoto')

        Contact.objects.create(
            name=name,
            phonenumber=phonenumber,
            address=address,
            image=profilephoto
        )

        return redirect('viewdata')

    return render(request, 'newfile1.html')


def viewdata(request):
    v = Contact.objects.all()
    return render(request, 'view_data.html', {'s': v})


def deletedata(request, id):
    Contact.objects.filter(id=id).delete()
    return redirect('viewdata')

def editdata(request, id):
    R = get_object_or_404(Contact, id=id)

    if request.method == 'POST':
        R.name = request.POST.get('name')
        R.phonenumber = request.POST.get('phonenumber')
        R.address = request.POST.get('address')

        if request.FILES.get('image'):
            R.image = request.FILES['image']

        R.save()

        return redirect('viewdata')

    return render(request, 'editdata.html', {'m': R})