from fastapi import FastAPI, UploadFile, File, Request
from fastapi.templating import Jinja2Templates
from database import init_db, get_all_jobs
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# ডাটাবেজ চালু করা
init_db()

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "results": None})

@app.post("/match")
async def match(request: Request, cv: UploadFile = File(...)):
    # সিভি পড়া
    reader = PyPDF2.PdfReader(cv.file)
    cv_text = "".join([p.extract_text() for p in reader.pages])
    
    # ডাটাবেজ থেকে সব জব আনা
    jobs = get_all_jobs()
    
    final_results = []
    if jobs:
        for job in jobs:
            texts = [cv_text, job['desc']]
            vectorizer = TfidfVectorizer()
            matrix = vectorizer.fit_transform(texts)
            score = round(cosine_similarity(matrix)[0][1] * 100, 1)
            
            final_results.append({
                "title": job['title'],
                "link": job['link'],
                "score": score
            })
        final_results = sorted(final_results, key=lambda x: x['score'], reverse=True)
    
    return templates.TemplateResponse("index.html", {"request": request, "results": final_results})