from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class lodin_serializer(TokenObtainPairSerializer):

    def validate(self, attrs):
        data = super().validate(attrs)

        data.update({"username":self.user.username,"is_superuser":self.user.is_superuser})

        return data