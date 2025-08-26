from django.shortcuts import render
from django.http import HttpResponse
import json


def loginPage(request):
    error=None
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        with open("login\credantials.json", "r") as data:
            users = json.load(data)

        for user in users:
            if user["email"] == email:
                if user["password"] == password:
                    return render(request,'landingPage.html',{"username":user["username"]})
                else:
                    error="Wrong Password"
                    break
        else:
            error="User not found"

    return render(request, 'loginPage.html',{"error":error})
