from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import date
from .models import Medicine, Sale, Employee

# =========================================================
# ADMIN LOGIN
# =========================================================
def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid Username or Password'})
    return render(request, 'admin_login.html')


# =========================================================
# ADMIN LOGOUT
# =========================================================
@login_required
def admin_logout(request):
    logout(request)
    return redirect('admin_login')


# =========================================================
# DASHBOARD
# =========================================================
@login_required
def dashboard(request):
    total_medicines = Medicine.objects.count()
    total_sales = Sale.objects.count()
    total_employees = Employee.objects.count()
    context = {
        'total_medicines': total_medicines,
        'total_sales': total_sales,
        'total_employees': total_employees,
    }
    return render(request, 'dashboard.html', context)


# =========================================================
# STOCK PAGE
# =========================================================
@login_required
def stock(request):
    medicines = Medicine.objects.all()
    today = date.today()
    return render(request, 'stock.html', {'medicines': medicines, 'today': today})


# =========================================================
# ADD MEDICINE
# =========================================================
@login_required
def add_medicine(request):
    if request.method == 'POST':
        Medicine.objects.create(
            name=request.POST.get('name'),
            company=request.POST.get('company'),
            quantity=request.POST.get('quantity'),
            price=request.POST.get('price'),
            expiry_date=request.POST.get('expiry_date'),
        )
        return redirect('stock')
    return render(request, 'add_medicine.html')


# =========================================================
# EDIT MEDICINE
# =========================================================
@login_required
def edit_medicine(request):
    if request.method == 'POST':
        med_id = request.POST.get('id')
        medicine = get_object_or_404(Medicine, id=med_id)
        medicine.name = request.POST.get('name')
        medicine.company = request.POST.get('company')
        medicine.quantity = request.POST.get('quantity')
        medicine.price = request.POST.get('price')
        medicine.expiry_date = request.POST.get('expiry_date')
        medicine.save()
        return redirect('stock')
    return redirect('stock')


# =========================================================
# DELETE MEDICINE
# =========================================================
@login_required
def delete_medicine(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    medicine.delete()
    return redirect('stock')


# =========================================================
# SELL MEDICINE
# =========================================================
@login_required
def sell_medicine(request):
    medicines = Medicine.objects.all()
    if request.method == 'POST':
        med_id = request.POST.get('medicine_id')
        quantity_sold = int(request.POST.get('quantity'))
        medicine = get_object_or_404(Medicine, id=med_id)

        if quantity_sold > medicine.quantity:
            return render(request, 'sell_medicine.html', {
                'medicines': medicines,
                'error': "Not enough stock!"
            })

        total_price = quantity_sold * medicine.price
        Sale.objects.create(
            medicine=medicine,
            quantity_sold=quantity_sold,
            total_price=total_price,
        )
        medicine.quantity -= quantity_sold
        medicine.save()
        return redirect('dashboard')

    return render(request, 'sell_medicine.html', {'medicines': medicines})


# =========================================================
# EMPLOYEE CRUD
# =========================================================
@login_required
def employee_list(request, id=None):

    # =======================
    # ADD EMPLOYEE
    # =======================
    if request.method == 'POST' and 'add_employee' in request.POST:
        name = request.POST.get('name')
        role = request.POST.get('role')
        salary = request.POST.get('salary')
        email = request.POST.get('email')

        # Check duplicate email
        if Employee.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect('employee_management')

        Employee.objects.create(
            name=name,
            role=role,
            salary=salary,
            email=email
        )
        return redirect('employee_management')

    # =======================
    # EDIT EMPLOYEE
    # =======================
    elif request.method == 'POST' and 'edit_employee' in request.POST:
        emp = get_object_or_404(Employee, id=id)
        emp.name = request.POST.get('name')
        emp.role = request.POST.get('role')
        emp.salary = request.POST.get('salary')
        emp.email = request.POST.get('email')

        # unique email check
        if Employee.objects.exclude(id=id).filter(email=emp.email).exists():
            messages.error(request, "Email already used by another employee!")
            return redirect('employee_management')

        emp.save()
        return redirect('employee_management')

    # =======================
    # DELETE EMPLOYEE
    # =======================
    elif request.method == 'POST' and 'delete_employee' in request.POST:
        emp = get_object_or_404(Employee, id=id)
        emp.delete()
        return redirect('employee_management')

    # =======================
    # SHOW EMPLOYEES
    # =======================
    employees = Employee.objects.all()
    return render(request, 'employees.html', {'employees': employees})


# =========================================================
# SALES REPORT
# =========================================================
@login_required
def sales_report(request):
    sales = Sale.objects.all().order_by('-id')
    total_sales_amount = sum(sale.total_price for sale in sales)
    context = {
        'sales': sales,
        'total_sales_amount': total_sales_amount
    }
    return render(request, 'sales_report.html', context)
