from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.models.schemas import Task, SearchResult
from src.services.tasks_service import tasks_service


class AIService:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def _prepare_corpus(self, tasks: List[Task]) -> List[str]:
        """将任务转换为Title + Description"""
        corpus = []
        for task in tasks:
            desc = task.description if task.description else ""
            # 加权,标题重复一次
            combined_text = f"{task.title} {task.title} {desc}"
            corpus.append(combined_text)
        return corpus

    def smart_search(self, query: str, limit: int = 3) -> List[SearchResult]:
        """
        Feature: Smart Semantic Search
        """
        tasks = tasks_service.get_tasks()
        if not tasks:
            return []

        corpus = self._prepare_corpus(tasks)

        # 计算 TF-IDF
        tfidf_matrix = self.vectorizer.fit_transform(corpus)

        # 转换查询词
        query_vec = self.vectorizer.transform([query])

        # 计算余弦相似度
        similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()

        # 排序取 Top N
        related_docs_indices = similarities.argsort()[::-1][:limit]

        results = []
        for idx in related_docs_indices:
            score = similarities[idx]
            if score > 0.1:  # 阈值过滤
                results.append(SearchResult(task=tasks[idx], similarity_score=float(score)))

        return results

    def find_similar_tasks(self, task_id: str, limit: int = 3) -> List[SearchResult]:
        """
        Feature: Similar Task Detection
        """
        tasks = tasks_service.get_tasks()
        if len(tasks) < 2:
            return []

        # 找到目标索引
        target_index = -1
        for i, t in enumerate(tasks):
            if t.id == task_id:
                target_index = i
                break

        if target_index == -1:
            return []

        corpus = self._prepare_corpus(tasks)

        # 矩阵计算
        tfidf_matrix = self.vectorizer.fit_transform(corpus)

        # 计算相似度矩阵
        cosine_sim_matrix = cosine_similarity(tfidf_matrix)

        #提取目标行
        sim_scores = list(enumerate(cosine_sim_matrix[target_index]))

        # 排序
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        # 过滤掉自己 (index 0)
        sim_scores = sim_scores[1:limit + 1]

        results = []
        for idx, score in sim_scores:
            if score > 0.1:
                results.append(SearchResult(task=tasks[idx], similarity_score=float(score)))

        return results


ai_service = AIService()