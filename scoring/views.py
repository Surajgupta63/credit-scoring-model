import joblib
import pandas as pd
from .serializers import CreditScoreInputSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

MODEL_PATH = "scoring/ml/credit_scoring_model.pkl"
SCALER_PATH = "scoring/ml/scaler.pkl"
COLUMNS_PATH = "scoring/ml/training_columns.pkl"

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
training_columns = joblib.load(COLUMNS_PATH)

NUMERIC_COLS = [
    'Age','Income','LoanAmount','CreditScore',
    'MonthsEmployed','NumCreditLines',
    'InterestRate','LoanTerm','DTIRatio'
]

CATEGORICAL_COLS = [
    "Education",
    "EmploymentType",
    "MaritalStatus",
    "LoanPurpose",
    "HasMortgage",
    "HasDependents",
    "HasCoSigner"
]

# Create your views here.
class CreditScoreAPIView(APIView):
    
    def post(self, request):
        serializer = CreditScoreInputSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # JSON to DataFrame
        df = pd.DataFrame([serializer.validated_data])
        
        # Encode categorical features
        df = pd.get_dummies(df, columns=CATEGORICAL_COLS, drop_first=True).astype(int)
        
        # Align with training schema
        df = df.reindex(columns=training_columns, fill_value=0)
        
        # Scaling numeric features
        df[NUMERIC_COLS] = scaler.transform(df[NUMERIC_COLS])
        
        # Predicting probability of default loans
        default_probability = model.predict_proba(df)[0][1]
        
        # Interanl Risk score
        risk_score = int(300 + (1 - default_probability) * 600)
        
        # Risk & decision
        if risk_score >= 750:
            risk, decision = "LOW", "APPROVE"
        elif risk_score >= 650:
            risk, decision = "MEDIUM", "MANUAL_REVIEW"
        else:
            risk, decision = "HIGH", "REJECT"

        return Response({
            "default_probability": round(default_probability, 2),
            "risk_score": risk_score,
            "risk_level": risk,
            "decision": decision
        }, status=status.HTTP_200_OK)
