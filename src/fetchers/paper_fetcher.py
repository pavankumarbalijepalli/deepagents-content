import json
import datetime
import pandas as pd
from huggingface_hub import HfApi

api = HfApi()

def fetch_papers(paper: str = None):
    """Fetch trending paper metadata from the Hugging Face Hub or return info for a
    single specified dataset.

    Behavior:
    - If `paper` is provided, attempt to fetch dataset information via
      HfApi.dataset_info and return a single-entry dict with basic metadata.
    - If `paper` is not provided, attempt to fetch the hub's daily/weekly
      papers (using list_daily_papers for the current ISO week), build a
      DataFrame, select the top 3 papers by upvotes, save them to a local
      JSON file named <YYYYMMDD>/papers_<YYYY-MM-DD>.json, and return the
      top-3 mapping.

    Args:
        paper: Optional dataset identifier (str). If provided, the function
            returns metadata for that single dataset instead of fetching
            trending papers.

    Returns:
        dict: A mapping of keys like "paper_1", "paper_2" ... to metadata
        dictionaries (containing at least paper_id, votes, title, summary),
        or an empty dict on failure or if no papers are found.
    """

    
    if paper:
        try:
            paper = api.dataset_info(paper)  # Use dataset_info as fallback
            return {"paper_1": {"paper_id": paper.id, "votes": 0, "title": paper.id.split('/')[-1], "summary": str(paper.tags) if hasattr(paper, 'tags') else ''}}
        except Exception:
            return {}

    # Use daily_papers endpoint via API directly
    try:
        # Get weekly trending papers from Hugging Face hub
        week = datetime.date.today().isocalendar().week
        today = datetime.date.today()
        papers = {"paper_id": [], "votes": [], "title": [], "summary": []}

        # Try fetching from HuggingFace daily papers
        try:
            for paper in api.list_daily_papers(week=f'{today.year}-W{week}'):
                papers["paper_id"].append(paper.id)
                papers["votes"].append(paper.upvotes)
                papers["title"].append(paper.title)
                papers['summary'].append(paper.summary)
        except Exception:
            return {}

        if not papers["paper_id"]:
            return {}

        paper_df = pd.DataFrame(papers)
        paper_df.sort_values(by="votes", ascending=False, inplace=True)
        top_3 = {}
        for i in range(min(3, len(paper_df))):
            top_3[f"paper_{i+1}"] = paper_df.iloc[i].to_dict()


        # Save to file
        import os
        savedir = today.strftime('%Y%m%d')
        os.makedirs(savedir, exist_ok=True)
        today_str = today.strftime('%Y-%m-%d')
        with open(f"{savedir}/papers_{today_str}.json", "w", encoding="utf-8") as f:
            f.write(json.dumps(top_3))
        print(f"Papers content saved to {savedir}/papers_{today_str}.json")
        return top_3

    except Exception:
        return {}