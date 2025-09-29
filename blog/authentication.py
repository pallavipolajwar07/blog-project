import os
import firebase_admin
from firebase_admin import auth, credentials
from rest_framework.authentication import BaseAuthentication
from rest_framework import authentication, exceptions
from django.conf import settings

cred_path = os.path.join(settings.BASE_DIR, "serviceAccountKey.json")
print("cred_path--",cred_path)

if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    print("cred---",cred)
    firebase_admin.initialize_app(cred)

class FirebaseAuthentication(authentication.BaseAuthentication):
    print("FirebaseAuthentication called")
    def authenticate(self, request):
        auth_header = request.headers.get("Authentication")
        print("All headers--",request.headers)
        print("auth_header: ",auth_header)
        # if not auth_header:
        #     return None # no credentials provided
        
        parts = auth_header.split()
        if parts[0].lower() != "bearer" or len(parts) != 2:
            raise exceptions.AuthenticationFailed("Invalid Authorisation header")
        
        id_token = parts[1]

        try:
            decoded_token = auth.verify_id_token(id_token)
        except Exception as e:
            raise exceptions.AuthenticationFailed(f"Invalid Firebase ID token: {str(e)}")
        # This is firebase user data
        uid = decoded_token.get("uid")
        return (uid, None)