from django.core.files.storage import FileSystemStorage
from django.shortcuts import render,redirect
from FurniApp.models import CategoryDb,ProductDb
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

from WebApp.models import ContactDb


# Create your views here.
def index(request):
    return render(request,'index.html')
def category(request):
    return render(request,'Category.html')
def save_category(request):
    if request.method == "POST":
        category_name=request.POST.get('category_name')
        category_type=request.POST.get('category_type')
        price=request.POST.get('price')
        image=request.FILES['image']
        description=request.POST.get('description')
        obj=CategoryDb(Category_Name=category_name,Category_type=category_type,Price=price,Image=image,Description=description)
        obj.save()
        return redirect('category')
def Display_category(request):
    categories=CategoryDb.objects.all()
    return render(request,'Display_category.html',{'categories':categories})
def edit_category(request,category_id):
    category_id=CategoryDb.objects.get(id=category_id)
    return render(request,'edit_category.html',{'category_id':category_id})
def update_category(request,cat_id):
    if request.method=="POST":
        category_name=request.POST.get('category_name')
        category_type=request.POST.get('category_type')
        price=request.POST.get('price')
        description=request.POST.get('description')
        try:
            image=request.FILES['image']
            fs=FileSystemStorage()
            file=fs.save(image.name,image)
        except MultiValueDictKeyError:
            file=CategoryDb.objects.get(id=cat_id).Image
        CategoryDb.objects.filter(id=cat_id).update(Category_Name=category_name,Category_type=category_type,Price=price,Image=file,Description=description)
        return redirect(Display_category)
def delete_category(request,c_id):
    category=CategoryDb.objects.filter(id=c_id)
    category.delete()
    return redirect('Display_category')
       # * * * * * * * * * * * * * * * * * * * * #
def product(request):
    categories=CategoryDb.objects.all()
    return render(request,'Product.html',{'categories':categories})
def save_product(request):
    if request.method == "POST":
        category_name=request.POST.get('category_name')
        product_name=request.POST.get('product_name')
        price=request.POST.get('price')
        image=request.FILES.get('image')
        description=request.POST.get('description')
        obj=ProductDb(Category_Name=category_name,Product_Name=product_name,Price=price,Image=image,Description=description)
        obj.save()
        return redirect('product')
def Display_product(request):
    products=ProductDb.objects.all()
    return render(request,'Display_product.html',{'products':products})
def edit_product(request,p_id):
    data=ProductDb.objects.get(id=p_id)
    categories=CategoryDb.objects.all()
    return render(request,'Edit_product.html',{'data':data,'categories':categories})

def update_product(request,pro_id):
    if request.method=="POST":
        category_name=request.POST.get('category_name')
        product_name=request.POST.get('product_name')
        price=request.POST.get('price')
        description=request.POST.get('description')
        try:
            image=request.FILES['image']
            fs=FileSystemStorage()
            file=fs.save(image.name,image)
        except MultiValueDictKeyError:
            file=ProductDb.objects.get(id=pro_id).Image
        ProductDb.objects.filter(id=pro_id).update(Category_Name=category_name,Product_Name=product_name,Price=price,Image=file,Description=description)
        return redirect(Display_product)
def delete_product(request,p_id):
    products=ProductDb.objects.filter(id=p_id)
    products.delete()
    return redirect(Display_product)
    # * * * * * * * * * * * * * * * * * * * * * #
def admin_page(request):
    return render(request,'Admin_page.html')

def admin_login(request):
    if request.method == "POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
    if User.objects.filter(username__contains=username).exists():
         x=authenticate(username=username,password=password)
         if x is not None:
             login(request,x)
             request.session['username']=username
             request.session['password']=password
             return redirect(index)
         else:
             return redirect(admin_page)
    else:
        return redirect(admin_page)
def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_page)
def Contact(request):
    data=ContactDb.objects.all()
    return render(request,'Contact.html',{'data':data})