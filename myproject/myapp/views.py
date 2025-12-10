from django.shortcuts import render, redirect
from django.http import HttpResponse
from myapp.models import *
from django.contrib.auth import authenticate, login as auth_login, logout

# Create your views here.

def main(request):
    return render(request, 'main.html')

# to show no of students and teachers in admin home page

def admin_half(request):
    dept_count = Department.objects.count()
    teacher_count = Teacher.objects.count()
    student_count = Student.objects.count()

    # pending_teachers = Teacher.objects.filter(approved=False).count()
    # pending_students = Student.objects.filter(approved=False).count()
    pending_teachers = 0
    pending_students = 0

    context = {
        'dept_count': dept_count,
        'teacher_count': teacher_count,
        'student_count': student_count,
        'pending_teachers': pending_teachers,
        'pending_students': pending_students,
    }
    return render(request, 'admin.html', context)


# --------------------------admin------------------------------


def add_reg(request):
    if request.method == 'GET':
        return render(request, 'ad_reg.html')
    else:
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        uname = request.POST['uname']
        pswd = request.POST['pswd']

        # Create admin user
        user = User.objects.create_superuser(
            first_name=fname,
            last_name=lname,
            email=email,
            username=uname,
            password=pswd,
            usertype='Admin'
        )
        user.save()
        return HttpResponse('<h3>Admin Registered Successfully! <a href="/login/">Login Here</a></h3>')


def add_dept(request):
    if request.method == 'GET':
        return render(request, 'add_dep.html')
    else:
        dep = request.POST['dept']
        data = Department.objects.create(department_name=dep)
        data.save()
        return redirect('admin_half')


def view_dept(request):
    data = Department.objects.all()
    return render(request, 'dept.html', {'data': data})


def dept_del(request, id):
    dept = Department.objects.get(id=id)
    dept.delete()
    return redirect('admin_half') 

# ------------------------------------student---------------
def stud(request):
    return render(request, 'stud.html')

def home(request):
    return render(request, 'home.html')


def studreg(request):
    if request.method == 'GET':
        dep = Department.objects.all()
        return render(request, 'studreg.html', {'dep': dep})
    else:
        f = request.POST['fname']
        l = request.POST['lname']
        a = request.POST['age']
        e = request.POST['email']
        ph = request.POST['phn']
        d = request.POST['depart']
        u = request.POST['uname']
        p = request.POST['pswd']
        user_data = User.objects.create_user(
            first_name=f,
            last_name=l,
            email=e,
            username=u,
            password=p,
            usertype='Student',
            is_active=False
        )
        user_data.save()

        stud_data = Student.objects.create(
            age=a,
            phone=ph,
            department_id_id=d,
            stud_id_id=user_data.id
        )
        stud_data.save()

        return render(request, 'studreg.html')


# ------------------------------------------------------


def student_view(request):
    data = Student.objects.all()
    return render(request, 'studentv.html', {'data': data})


def student_approve(request, id):
    stud = Student.objects.get(id=id)
    stud.stud_id.is_active = True
    stud.stud_id.save()
    return redirect(student_view)


def stud_del(request, id):
    stud = Student.objects.filter(id=id)
    user = Student.objects.get(id=id)
    data = user.stud_id
    stud.delete()
    data.delete()
    return redirect(student_view)


# login page


def loginData(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    else:
        uname = request.POST['uname']
        pswd = request.POST['pswd']

        user = authenticate(request, username=uname, password=pswd)

        if user is not None and user.usertype == 'Student' and user.is_active:
            auth_login(request, user)
            request.session['studid'] = user.id
            return redirect('/stud_edit/')  

        elif user is not None and user.is_superuser:
            auth_login(request, user)
            request.session['adminid'] = user.id
            return redirect('/addmin/')

        elif user is not None and user.usertype == 'Teacher' and user.is_active:
            auth_login(request, user)
            request.session['teachid'] = user.id
            return redirect( 'teacherpro')
       

        else:
            return render(request, 'login.html')

def stud_edit(request):
    if request.method == 'GET':
        stud = request.session.get('studid')
        print('session id: ', stud)
        userdata = User.objects.get(id=stud)
        data = Student.objects.get(stud_id=userdata)
        return render(request, 'studpro.html', {'stud': data, 'user': userdata})
    else:
        return redirect(student_view)



def stud_update(request, ids):
    stud = Student.objects.get(id=ids)
    sid = stud.stud_id
    user = User.objects.get(id=sid.id)
    user.first_name = request.POST['fname']
    user.last_name = request.POST['lname']
    stud.age = request.POST['age']
    user.email = request.POST['email']   
    stud.phone = request.POST['phn']
    user.save()
    stud.save()
    return redirect(stud_edit)



def lgout(request):
    logout(request)
    return redirect(main)

# ------------------------------Teacher------------------------



def tchrreg(request):
    if request.method == 'GET':
        dep = Department.objects.all()
        return render(request, 'tchrreg.html', {'dep': dep})
    else:
        f = request.POST['fname']
        l = request.POST['lname']
        a = request.POST['age']
        e = request.POST['email']
        ph = request.POST['phn']
        d = request.POST['depart']
        u = request.POST['t_uname']
        p = request.POST['t_pswd']
        user_data = User.objects.create_user(
            first_name=f,
            last_name=l,
            email=e,
            username=u,
            password=p,
            usertype='Teacher',
            is_active=False
        )
        user_data.save()

        tchr_data = Teacher.objects.create(
            age=a,
            phone=ph,
            department_id_id=d,
            teach_id_id=user_data.id
        )
        tchr_data.save()

        return render(request, 'tchrreg.html')
    
def tchr(request):
    return render(request,'tchr.html')

def tchr_view(request):
    data = Teacher.objects.all()
    return render(request, 'tchrview.html', {'data': data})


def tchr_approve(request, id):
    tchr = Teacher.objects.get(id=id)
    tchr.teach_id.is_active = True
    tchr.teach_id.save()
    return redirect(tchr_view)


def tchr_del(request, id):
    tchr = Teacher.objects.filter(id=id)
    user = Teacher.objects.get(id=id)
    data = user.teach_id
    tchr.delete()
    data.delete()
    return redirect(tchr_view) 


def tchr_edit(request):
    if request.method == 'GET':
        teach = request.session.get('teachid')
        print('session id.......................................hello: ', teach)
        userdata = User.objects.get(id=teach)
        data = Teacher.objects.get(teach_id=userdata.id)
        return render(request, 'tchr_edit.html', {'teach': data, 'user': userdata})


def tchr_update(request, idp):
    teach = Teacher.objects.get(id=idp)
    tid = teach.teach_id
    user = User.objects.get(id=tid.id)
    user.first_name = request.POST['fname']
    user.last_name = request.POST['lname']
    user.email = request.POST['email']
    teach.age = request.POST['age']
    teach.phone = request.POST['phn']
    user.save()
    teach.save()
    return redirect('/tchr_edit/')

def tchr_stud_view(request):
    teacher = Teacher.objects.filter(teach_id=request.user).first()
    students = Student.objects.none()
    if teacher:
        students = Student.objects.filter(department_id=teacher.department_id).select_related('stud_id',
                                                                                              'department_id')
        return render(request, 'viewdeptstud.html', {'students': students})
    


