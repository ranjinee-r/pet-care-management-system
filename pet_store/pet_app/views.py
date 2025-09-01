from django.shortcuts import render
from pet_app. models import *
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.contenttypes.models import ContentType
from .models import Register, Pets, PetFoods, PetAccessories, Cart, CartItem
# Create your views here.
def home(request):
    return render(request,'index.html')

def login(request):
    if request.method=="POST" and 'submit' in request.POST:
        username=request.POST['username']
        password=request.POST['password']
        
        try:
            user=Login.objects.get(username=username,password=password)
            request.session['login_id']=user.id
            
            if user.usertype=="admin":
                return HttpResponse('<script>alert("Welcome Admin"); window.location="/admin_home/"</script>')
            
            elif user.usertype=="user":
                return HttpResponse('<script>alert("Welcome User");window.location="/user_home/"</script>')
            
            elif user.usertype=="trainer":
                return HttpResponse('<script>alert("Welcome Trainer");window.location="/trainer_home/"</script>')
            
            elif user.usertype=="petstore":
                return HttpResponse('<script>alert("Welcome Pet Store");window.location="/petstore_home/"</script>')
            
            else:
                return HttpResponse('<script>alert("Invalid User Type");window.location="/login/"</script>')
            
        except Login.DoesNotExist:
            return HttpResponse('<script>alert("Invalid Credentials");window.location="/login/"</script>')
    return render(request,'login.html')

def register(request):
    if request.method=="POST" and 'submit' in request.POST:
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        gender=request.POST['gender']
        phone_number=request.POST['phone_number']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']
        usertype=request.POST['usertype']
        if Register.objects.filter(email=email).exists():
            return HttpResponse('<script>alert("email already exists"); window.location="/register/"</script>')
        
        if Register.objects.filter(phone_number=phone_number).exists():
            return HttpResponse('<script>alert("Phone number already exists"); window.location="/register/"</script>')
        
        if Login.objects.filter(username=username).exists():
            return HttpResponse('<script>alert("Username already exists"); window.location="/register/"</script>')
        
        logi=Login(username=username,password=password,usertype=usertype)
        logi.save()

        reg=Register(first_name=first_name,last_name=last_name,gender=gender,phone_number=phone_number,email=email,LOGIN=logi)
        reg.save()
        return HttpResponse('<script>alert("Registered Successfully"); window.location="/login/"</script>')
    return render(request,'register.html')

def admin_home(request):
    return render(request,'admin_home.html')

def user_home(request):
    pet=Pets.objects.all()
    pet_food=PetFoods.objects.all()
    pet_accessory=PetAccessories.objects.all()
    return render(request,'user_home.html',{'pets':pet,'pet_foods':pet_food,'pet_accessories':pet_accessory})

def trainer_home(request):
    return render(request,'trainer_home.html')

def petstore_home(request):
    id = request.session['login_id']
    pets=Pets.objects.filter(REGISTER__LOGIN=id)
    pet_foods=PetFoods.objects.filter(REGISTER__LOGIN=id)
    pet_accessories=PetAccessories.objects.filter(REGISTER__LOGIN=id)
    return render(request,'petstore_home.html',{'pets':pets,'pet_foods':pet_foods,'pet_accessories':pet_accessories})

def profile(request):
    id = request.session['login_id']
    login = Login.objects.get(id=id)
    user = Register.objects.get(LOGIN=login)
    return render(request,'profile.html',{'user':user,'login':login})

def edit_profile(request,id):
    login=Login.objects.get(id=id)
    user=Register.objects.get(LOGIN=login)
    if request.method=="POST" and 'update' in request.POST:
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        gender=request.POST.get('gender')
        phone_number=request.POST.get('phone_number')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        user.first_name=first_name
        user.last_name=last_name
        user.gender=gender
        user.phone_number=phone_number
        user.email=email
        login.username=username
        login.password=password
        user.save()
        login.save()
        return HttpResponse('<script>alert("Profile updated successfully"); window.location="/profile/"</script>')
    return render(request,'edit_profile.html',{'user':user, 'login':login})

def add_pets(request):
    if request.method=="POST" and 'submit' in request.POST:
        pet_name=request.POST['pet_name']
        pet_age=request.POST['pet_age']
        pet_type=request.POST['pet_type']
        price=request.POST['price']
        pet_image=request.FILES['pet_image']
        pet=Pets(pet_name=pet_name,pet_age=pet_age,pet_type=pet_type,price=price,pet_image=pet_image,REGISTER=Register.objects.get(LOGIN=request.session['login_id']))
        pet.save()
        return HttpResponse('<script>alert("Pet added successfully"); window.location="/petstore_home/"</script>')
    return render(request,'add_pets.html')

def add_pet_foods(request):
    if request.method=="POST" and 'submit' in request.POST:
        food_name=request.POST['food_name']
        quantity=request.POST['quantity']
        price=request.POST['price']
        food_image=request.FILES['food_image']
        food=PetFoods(food_name=food_name,quantity=quantity,price=price,food_image=food_image,REGISTER=Register.objects.get(LOGIN=request.session['login_id']))
        food.save()
        return HttpResponse('<script>alert("Pet food added successfully"); window.location="/petstore_home/"</script>')
    return render(request,'add_pet_foods.html')

def add_pet_accessories(request):
    if request.method=="POST" and 'submit' in request.POST:
        accessory_name=request.POST['accessory_name']
        quantity=request.POST['quantity']
        price=request.POST['price']
        accessory_image=request.FILES['accessory_image']
        accessory=PetAccessories(accessory_name=accessory_name,quantity=quantity,price=price,accessory_image=accessory_image,REGISTER=Register.objects.get(LOGIN=request.session['login_id']))
        accessory.save()
        return HttpResponse('<script>alert("Pet accessory added successfully"); window.location="/petstore_home/"</script>')
    return render(request,'add_pet_accessories.html')

def edit_pets(request,id):
    pet=Pets.objects.get(id=id)
    if request.method=="POST" and "update" in request.POST:
        pet_name=request.POST.get('pet_name')
        pet_age=request.POST.get('pet_age')
        pet_type=request.POST.get('pet_type')
        price=request.POST.get('price')
        pet_image=request.FILES.get('pet_image')
        pet.pet_name=pet_name
        pet.pet_age=pet_age
        pet.pet_type=pet_type
        pet.price=price
        if pet_image:
            pet.pet_image=pet_image
        pet.save()
        return HttpResponse('<script>alert("Pet updated successfully"); window.location="/petstore_home/"</script>')
    return render(request,'edit_pets.html',{'pet':pet})

def edit_pet_foods(request,id):
    food=PetFoods.objects.get(id=id)
    if request.method=="POST" and "update" in request.POST:
        food_name=request.POST.get('food_name')
        quantity=request.POST.get('quantity')
        price=request.POST.get('price')
        food_image=request.FILES.get('food_image')
        food.food_name=food_name
        food.quantity=quantity
        food.price=price
        if food_image:
            food.food_image=food_image
        food.save()
        return HttpResponse('<script>alert("Pet food updated successfully"); window.location="/petstore_home/"</script>')
    return render(request,'edit_pet_foods.html',{'food':food})

def edit_pet_accessories(request,id):
    accessory=PetAccessories.objects.get(id=id)
    if request.method=="POST" and "update" in request.POST:
        accessory_name=request.POST.get('accessory_name')
        quantity=request.POST.get('quantity')
        price=request.POST.get('price')
        accessory_image=request.FILES.get('accessory_image')
        accessory.accessory_name=accessory_name
        accessory.quantity=quantity
        accessory.price=price
        if accessory_image:
            accessory.accessory_image=accessory_image
        accessory.save()
        return HttpResponse('<script>alert("Pet accessory updated successfully"); window.location="/petstore_home/"</script>')
    return render(request,'edit_pet_accessories.html',{'accessory':accessory})

def delete_pets(request,id):
    pet=Pets.objects.get(id=id)
    pet.delete()
    return HttpResponse('<script>alert("Pet deleted successfully"); window.location="/petstore_home/"</script>')

def delete_pet_foods(request,id):
    food=PetFoods.objects.get(id=id)
    food.delete()
    return HttpResponse('<script>alert("Pet food deleted successfully"); window.location="/petstore_home/"</script>')

def delete_pet_accessories(request,id):
    accessory=PetAccessories.objects.get(id=id)
    accessory.delete()
    return HttpResponse('<script>alert("Pet accessory deleted successfully"); window.location="/petstore_home/"</script>')

def get_user_cart(request):
    user_id = request.session.get('login_id')
    if not user_id:
        return None  # Or redirect to login page
    user = get_object_or_404(Register, id=user_id)
    cart, created = Cart.objects.get_or_create(user=user)
    return cart

# Add item to cart
def add_to_cart(request, type, item_id):
    cart = get_user_cart(request)
    if not cart:
        return redirect('login')  # fallback if user not logged in

    # Select the product model
    if type == 'pet':
        product = get_object_or_404(Pets, id=item_id)
    elif type == 'food':
        product = get_object_or_404(PetFoods, id=item_id)
    elif type == 'accessory':
        product = get_object_or_404(PetAccessories, id=item_id)
    else:
        return redirect('user_home')  # fallback

    # Create or update cart item
    content_type = ContentType.objects.get_for_model(product)
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        content_type=content_type,
        object_id=product.id,
        defaults={'quantity': 1}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('view_cart')

# View cart
def view_cart(request):
    cart = get_user_cart(request)
    if not cart:
        return render(request, 'cart.html', {'cart': None})
    return render(request, 'cart.html', {'cart': cart})

# Remove item from cart
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('view_cart')

# Update cart quantity
def update_cart_quantity(request, item_id, action):
    item = get_object_or_404(CartItem, id=item_id)
    if action == 'increase':
        item.quantity += 1
    elif action == 'decrease' and item.quantity > 1:
        item.quantity -= 1
    item.save()
    return redirect('view_cart')