from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import os
import sys

# Add parent directory to sys.path to access customer_care_agent
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from .customer_care_agent import CustomerCareAgent

# Initialize the agent
agent = CustomerCareAgent()

def index(request):
    """Render the main chatbot page."""
    return render(request, 'customer_care/index.html')

@csrf_exempt  # Disable CSRF for simplicity (use CSRF tokens in production)

def handle_query(request):
    """Handle customer queries via POST."""
    if request.method == 'POST':
        data = json.loads(request.body)
        query = data.get('query', '')
        response = agent.process_query(query)
        return JsonResponse({'response': response})
    return JsonResponse({'error': 'Invalid request'}, status=400)
