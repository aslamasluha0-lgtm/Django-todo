from django.test import TestCase
from django.urls import reverse

from .models import Task


class EditTaskTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(task='Original task')

    def test_edit_page_contains_current_task(self):
        response = self.client.get(reverse('edit_task', args=[self.task.id]))

        self.assertContains(response, 'Original task')

    def test_edit_task_updates_and_redirects(self):
        response = self.client.post(
            reverse('edit_task', args=[self.task.id]),
            {'task': 'Updated task'},
        )

        self.task.refresh_from_db()
        self.assertEqual(self.task.task, 'Updated task')
        self.assertRedirects(response, reverse('home'))
