from ai_engine.embeddings.embedding_generator import generate_embedding
from ai_engine.matching.similarity_calculator import calculate_similarity

def match_skills(resume_skills, jd_skills, threshold=0.6):
    matched = []
    missing = []

    for jd_skill in jd_skills:
        jd_vec = generate_embedding(jd_skill)
        found = False

        for res_skill in resume_skills:
            res_vec = generate_embedding(res_skill)
            score = calculate_similarity(jd_vec, res_vec)

            if score >= threshold:
                matched.append(jd_skill)
                found = True
                break

        if not found:
            missing.append(jd_skill)

    return matched, missing
