import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE"),

import django
django.setup()

from MainApp.models import Topic

topics = Topic.objects.all()

for topic in topics:
    print(topic.id, topic)




