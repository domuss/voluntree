import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('organization', '0013_event_check_in_activated'),
        ('volunteer', '0004_alter_subscription_showed_up_at'),
    ]

    operations = [
        migrations.CreateModel(
            name='EventInterest',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('event', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='interests', to='organization.event')),
                ('volunteer', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='event_interests', to='volunteer.volunteer')),
            ],
            options={
                'verbose_name': 'Interesse em evento',
                'verbose_name_plural': 'Interesses em eventos',
                'ordering': ['-created_at', '-pk'],
                'constraints': [models.UniqueConstraint(fields=('volunteer', 'event'), name='unique_volunteer_event_interest')],
            },
        ),
    ]
