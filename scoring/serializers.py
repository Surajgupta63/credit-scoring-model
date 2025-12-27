from rest_framework import serializers

class CreditScoreInputSerializer(serializers.Serializer):
    Age = serializers.IntegerField()
    Income = serializers.FloatField()
    LoanAmount = serializers.FloatField()
    CreditScore = serializers.IntegerField()
    MonthsEmployed = serializers.IntegerField()
    NumCreditLines = serializers.IntegerField()
    InterestRate = serializers.FloatField()
    LoanTerm = serializers.IntegerField()
    DTIRatio = serializers.FloatField()
    Education = serializers.CharField()
    EmploymentType = serializers.CharField()
    MaritalStatus = serializers.CharField()
    LoanPurpose = serializers.CharField()
    HasMortgage = serializers.CharField()
    HasDependents = serializers.CharField()
    HasCoSigner = serializers.CharField()
