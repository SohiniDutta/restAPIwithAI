from django.shortcuts import render
from django.http import JsonResponse
from transformers import pipeline
import json
sentiment_analyzer = pipeline("sentiment-analysis")
summarizer = pipeline("summarization")
translator = pipeline("translation_en_to_fr")

# Create your views here.
def index(request):
    return render(request,'index.html')


def sentiment(request):
    if request.method == 'POST':
        userdata = json.loads(request.body)
        rawdata  = userdata.get('text','')
        text     = sentiment_analyzer(rawdata)[0]
        return JsonResponse({'sentiment':text['label']})
def summarize(request):
     if request.method == 'POST':
        userdata = json.loads(request.body)
        rawdata  = userdata.get('text','')
        text     = summarizer(rawdata,max_length=40,min_length=10,do_sample=False)[0]['summary_text']
        return JsonResponse({'summary':text})

def translate(request):
    if request.method == 'POST':
        userdata = json.loads(request.body)
        rawdata  = userdata.get('text','')
        text     = translator(rawdata)[0]['translation_text']
        return JsonResponse({'translation':text})


