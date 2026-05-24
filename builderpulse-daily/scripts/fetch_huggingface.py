#!/usr/bin/env python3
"""
fetch_huggingface.py — HuggingFace 热门模型采集
数据源：HuggingFace Hub API (huggingface.co/api)
"""
import json
from fetcher import http_get_json


HF_HEADERS = {
    'User-Agent': 'BuilderPulse/1.0',
    'Accept': 'application/json',
}


def fetch_hf_trending_models(limit=15):
    """获取 HF 趋势模型"""
    # 使用正确的 HF API 端点
    url = f"https://huggingface.co/api/models?sort=trending&direction=-1&limit={limit}"
    data = http_get_json(url, headers=HF_HEADERS)
    if not data:
        return []
    
    results = []
    for model in data:
        model_id = model.get('id', '')
        if not model_id:
            continue
        results.append({
            'title': model_id,
            'url': f"https://huggingface.co/{model_id}",
            'description': model.get('model_description', ''),
            'likes': model.get('likes', 0),
            'downloads': model.get('downloads', 0),
            'pipeline_tag': model.get('pipeline_tag', ''),
            'author': model_id.split('/')[0] if '/' in model_id else model_id,
            'source': 'HuggingFace',
            'section': 'huggingface',
        })
    return results


def fetch_hf_spaces(limit=10):
    """获取 HF 热门 Spaces（可直接体验的 AI 应用）"""
    url = f"https://huggingface.co/api/spaces?sort=trending&direction=-1&limit={limit}"
    data = http_get_json(url, headers=HF_HEADERS)
    if not data:
        return []
    
    results = []
    for space in data:
        space_id = space.get('id', '')
        if not space_id:
            continue
        results.append({
            'title': space_id,
            'url': f"https://huggingface.co/spaces/{space_id}",
            'description': space.get('description', ''),
            'likes': space.get('likes', 0),
            'author': space_id.split('/')[0] if '/' in space_id else space_id,
            'sdk': space.get('sdk', ''),
            'source': 'HuggingFace',
            'section': 'huggingface_spaces',
        })
    return results


if __name__ == '__main__':
    models = fetch_hf_trending_models(10)
    print(json.dumps(models, ensure_ascii=False, indent=2))
