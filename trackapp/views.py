
from ast import Is

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login 
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

#------------this is for model 1--------------------------------------------------------
class Registration(APIView):
    def post(self,request):
        firstname=request.data.get('firstname')
        lastname=request.data.get('lastname')
        email=request.data.get('email')
        username=request.data.get('username')
        password=request.data.get('password')
        city=request.data.get('city')
        phone_number=request.data.get('phone_number')
        CustomUser.objects.create_user(
        first_name=firstname,
        last_name=lastname,
        email=email,
        username=username,
        password=password,
        city=city,
        phone_number=phone_number
        )
        return Response("user created")

class Login(APIView):
    def post(self,request):
        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            refresh=RefreshToken.for_user(user)
            return Response({
                'refresh':str(refresh),
                'access':str(refresh.access_token),
                "user_id":user.id,
                "username":user.username,
                "password":user.password,
                "email":user.email,
            })
        else:
            return Response("invalid credentials")  

class getUser(ListAPIView):
    permission_classes = [IsAdminUser]
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

    

class logout(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response("Logout successful")
        except Exception as e:
            return Response("Invalid token or token already blacklisted")    

#------------------------------------------------------------------------------------------------------------------------------
class CategoryView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    
class CategoryDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

#---------------------------------------------------------------------------------------------------

class IncomeView(ListCreateAPIView):
    serializer_class = IncomeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class IncomeDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = IncomeSerializer
    permission_classes = [IsAuthenticated]   

    def get_queryset(self):
       return Income.objects.filter(user=self.request.user)

#---------------------------------------------------------------------------------------------------         

class ExpenseView(ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)  

class ExpenseDetailView(RetrieveUpdateDestroyAPIView):
    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]   

class UserTotalexpense(APIView):
    def get(self, request):
        totalincome= Income.objects.filter(user=self.request.user)
        inctotal=0
        for i in totalincome:
            inctotal=i.amount+inctotal
        totalexpense=Expense.objects.filter(user=self.request.user)
        extotal=0
        for i in totalexpense:
            extotal=i.amount+extotal
        remainBalance=inctotal-extotal        
        return Response({"totalincome":inctotal,"totalexpense":extotal,"remainingBalance":float(remainBalance)})
    
                        

