from django.shortcuts import render, redirect
from home.models import studentAttendance

# Create your views here.

def homePge(request):

    # Here we create a  Query
    allStudent = studentAttendance.objects.all()  # It retrivies Objects from the DB
    # Here we create a context to 
    context = {
        "allStudent": allStudent
    }
    return render(request, "index.html", context)




def addPage(request):

    if request.method == 'POST':
       body = request.POST
       s_name = body.get("name")
       s_id = body.get("student_id")
       s_presence = body.get("is_present")
       s_date = body.get("datetime")

    # create a New object
       new_student = studentAttendance()
       new_student.name = s_name
       new_student.student_id = s_id
       new_student.is_present = s_presence == "true"
       new_student.date = s_date
       new_student.save()
       return redirect ("/")
   

    return render(request, "addstudent.html")

def viewPage(request, id):
        # get the student 
    selected_studentAttendance = studentAttendance.objects.get(pk=id)

    context = {
            "studentAttendance": selected_studentAttendance
        }

    return render(request, "viewsPage.html", context)

def updatePage(request, id):

    selected_studentAttendance = studentAttendance.objects.get(pk=id)

    if request.method == 'POST' :

        body = request.POST

        # Update the Student Attendance

    context = {
            "studentAttendance": selected_studentAttendance
        }


    return render(request, "Update.html", context)

    
def deletePage(request, id):

    selected_studentAttendance = studentAttendance.objects.get(pk=id)
    selected_studentAttendance.delete()

    return redirect('/')

