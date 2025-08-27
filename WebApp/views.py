from django.shortcuts import render,redirect
from FurniApp.models import CategoryDb,ProductDb
from WebApp.models import RegisterDb, ContactDb, CartDb,OrderDb
from WebApp.decorators import session_login_required
import razorpay

# Create your views here.
def home_page(request):
    categories=CategoryDb.objects.all()
    return render(request,'Home.html',{'categories':categories})
def all_products(request):
    products=ProductDb.objects.all()
    return render(request,'All_products.html',{'products':products})
def single_product(request,product_id):
    products=ProductDb.objects.get(id=product_id)
    return render(request,'single_product.html',{'products':products})
def Filtered_products(request,cat_name):
    products=ProductDb.objects.filter(Category_Name=cat_name)
    categories=CategoryDb.objects.all()
    return render(request,'Filtered_products.html',{'products':products,'categories':categories})
def Services(request):
    return render(request,'Services.html')
def About_us(request):
    return render(request,'About_us.html')
def Contact_us(request):
    return render(request,'Contact_us.html')
def save_contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        obj=ContactDb(Name=name,Email=email,Subject=subject,Message=message)
        obj.save()
        return redirect(Contact_us)

def user_registration(request):
    return render(request,'User_Registration.html')
def save_registration(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        email=request.POST.get('email')
        obj=RegisterDb(Username=username,Password=password,Confirm_Password=confirm_password,Email=email)
        obj.save()
        return redirect(user_registration)
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        if RegisterDb.objects.filter(Username=username,Password=password).exists():
            request.session['Username'] = username
            request.session['Password'] = password
            return redirect(home_page)
        else:
            return redirect(user_registration)
    else:
        return redirect(user_registration)
def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(home_page)
def cart(request):
    categories=CategoryDb.objects.all()
    cart_total=0
    username=request.session.get('Username')
    if username:
        cart_total=CartDb.objects.filter(Username=username).count()
    sub_total=0
    Delivery_charge=0
    total_amount=0
    data = CartDb.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total+=i.TotalPrice
        if sub_total>500:
            Delivery_charge=50
        else:
            Delivery_charge=100
        total_amount=sub_total+Delivery_charge
    return render(request,'Cart.html',{'categories':categories,'data':data,'cart_total':cart_total,
                                       'sub_total':sub_total,'Delivery_charge':Delivery_charge,'total_amount':total_amount})
@session_login_required
def save_to_cart(request):
    if request.method=="POST":
       pro_name=request.POST.get('pname')
       quantity=int(request.POST.get('quantity'))
       price=int(request.POST.get('price'))
       total_price=int(request.POST.get('total_price'))
       username=request.POST.get('username')
       existing_cart_items=CartDb.objects.filter(Username=username,ProductName=pro_name)
       if existing_cart_items.exists():
           cart_item=existing_cart_items.first()
           total_quantity=cart_item.Quantity + quantity
           cart_item.Quantity=total_quantity
           cart_item.TotalPrice=cart_item.Quantity*cart_item.Price
           cart_item.save()
           #delete other duplicate entries if any
           if existing_cart_items.count()>1:
               existing_cart_items.exclude(id=cart_item.id).delete()
       else:
            # if not exist add as a new cart item
            product=ProductDb.objects.filter(Product_Name=pro_name).first()
            img=product.Image if product else None

            obj=CartDb(ProductName=pro_name,Quantity=quantity,Price=price,
                          TotalPrice=total_price,Username=username,Prod_Image=img)
            obj.save()
       return redirect(cart)
@session_login_required
def update_cart_quantity(request,item_id):
    if request.method=="POST":
        qty=request.POST.get('action')
        try:
            cart_item=CartDb.objects.get(id=item_id)
            if qty=="increase":
                cart_item.Quantity+=1
            elif qty=="decrease":
                if cart_item.Quantity>1:
                    cart_item.Quantity-=1
                else:
                    cart_item.delete()
                    return redirect(cart)
            cart_item.TotalPrice=cart_item.Quantity*cart_item.Price
            cart_item.save()
        except CartDb.DoesNotExist:
            pass
    return redirect(cart)
def delete_cart_item(request,item_id):
    data=CartDb.objects.filter(id=item_id)
    data.delete()
    return redirect(cart)
def Checkout(request):
    categories=CategoryDb.objects.all()
    cart_total=0
    username=request.session.get('Username')
    if username:
        cart_total=CartDb.objects.filter(Username=username).count()

    sub_total=0
    Delivery_charge=0
    total_amount=0

    data=CartDb.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total+=i.TotalPrice
        if sub_total>500:
            Delivery_charge=50
        else:
            Delivery_charge=100
        total_amount=sub_total+Delivery_charge
    return render(request,'Checkout.html',{'categories':categories,
                                           'sub_total':sub_total,'total_amount':total_amount,
                                           'Delivery_charge':Delivery_charge,'cart_total':cart_total})
def save_billing_items(request):
    if request.method=='POST':
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        place=request.POST.get('place')
        address=request.POST.get('address')
        mobile=request.POST.get('mobile')
        state=request.POST.get('state')
        pincode=request.POST.get('pincode')
        total_price=request.POST.get('total_price')
        obj=OrderDb(First_Name=first_name,Last_Name=last_name,Place=place,Pin=pincode,Address=address,Mobile=mobile,State=state,TotalPrice=total_price)
        obj.save()
        return redirect(Payment)

def Payment(request):
    categories = CategoryDb.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = CartDb.objects.filter(Username=username).count()

        # Adding details for payment
        # Retreive the data from OrderDb with the specified Id
        customer = OrderDb.objects.order_by('-id').first()

        # Get the amount of the specified customer
        payy = customer.TotalPrice
        amount = int(payy * 100)
        payy_str = str(amount)
        if request.method == 'POST':
            order_currency = 'INR'
            client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
            payment = client.order.create({'amount': amount, 'currency': order_currency})
    return render(request, 'Payment.html', {'categories': categories, 'cart_total': cart_total,'payy_str':payy_str})












