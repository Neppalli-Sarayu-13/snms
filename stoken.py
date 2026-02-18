from itsdangerous import URLSafeTimedSerializer
secret_key='sarayu@143'
def endata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.dumps(data,salt='sarayu@123')

def dndata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.loads(data,salt='sarayu@123')
