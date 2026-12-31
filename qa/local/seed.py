from django.conf import settings
from django.core.management import call_command
from django.core.mail import send_mail
from features.core.models import User
from features.organization.models import Membership, AcademicTerm, Family, RoleAssignment
from features.teaching_plan.models import TeachingPlan
import json, secrets

assert settings.SETTINGS_MODULE == 'qa_local' and settings.EMAIL_PORT == 21025
assert settings.DATABASES['default']['PORT'] == '25439'
call_command('seed_organization')
term = AcademicTerm(academic_year='27', semester_period='夏',label='27 夏',is_active=True)
term.save(None)
call_command('seed_rubric',term=term.label)
password = secrets.token_urlsafe(24)
users = {r:User.objects.create_user(email=r+'@example.test',name=r,password=password)
         for r in ['leader','parent','writer','reviewer']}
RoleAssignment(user=users['leader'],term=term,role='leader').save(None)
family = Family.objects.get(name='利稻')
# Same family, different author, no relationship to the submitted plan.
other = User.objects.create_user(email='unrelated@example.test',name='unrelated',password=password)
Membership(user=other,term=term,family=family).save(None)
RoleAssignment(user=other,term=term,role='writer',family=family).save(None)
plan = TeachingPlan.objects.create(tp_name='QA 紙飛機',team=family.name,academic_year='27',
 semester_period='夏',category='自然',grade='三年級',duration=40,objectives='飛行',outline='摺紙',
 content='試飛',term=term,family=family,sheet_pdf='https://drive.google.com/file/d/local-qa-sheet/view',
 slide_pdf='https://drive.google.com/file/d/local-qa-slide/view')
plan.writers.add(users['writer'])
with open('../fixture.json','w') as f:
    json.dump(dict(password=password,term=str(term.id),plan=str(plan.id),family=str(family.id),
        other=str(Family.objects.get(name='電光').id),reviewer=str(users['reviewer'].id)),f)
send_mail('QA SMTP check','Local only',None,['probe@example.test'])
