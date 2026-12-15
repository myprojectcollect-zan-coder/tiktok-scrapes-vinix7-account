from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parents[2]
comment_file_json_1 = BASE_DIR / "results" / "comments_post_1.json"
comment_file_json_2 = BASE_DIR / "results" / "comments_post_2.json"

OUTPUT_DIR = BASE_DIR / "data_sentiment"
OUTPUT_DIR.mkdir(exist_ok=True, parents=True)

merged_json = []

with comment_file_json_1.open("r", encoding="utf-8") as file1:
          datas1 = json.load(file1)
          print("="*5, "DATA COMMENT JSON 1", "="*5)
          print(json.dumps(datas1, indent=4))
          print("="*9, "\n")
          extracted1 = []
          for data in datas1:
                    extracted1.append(
                              {"nickname": data["nickname"], "comment" : data["text"]}
                              )
          print(extracted1)
          with (OUTPUT_DIR / "user_comments_1.json").open("w", encoding="utf-8") as data_file1:
                    json.dump(extracted1, data_file1, indent=4, ensure_ascii=False)
                    # print(user_comments_1)
                    
          with comment_file_json_2.open("r", encoding="utf-8") as file2:
                    datas2 = json.load(file2)
                    extracted2 = []
                    for data in datas2:
                              extracted2.append(
                                        {"nickname": data["nickname"], "comment": data["text"]}
                                        )
                              
                    with (OUTPUT_DIR / "user_comments_2.json").open("w", encoding="utf-8") as data_file2:
                              json.dump(extracted2, data_file2, indent=4, ensure_ascii=False)
                              # print(user_comments_2)
def data_file_merge(merge_file):
          files = [
                    BASE_DIR / "data_sentiment" / "user_comments_1.json",
                    BASE_DIR / "data_sentiment" / "user_comments_2.json",
                    BASE_DIR / "data_sentiment" / "user_comments_3.json",
          ]
          for file in files:
                    with file.open("r", encoding="utf-8") as f:
                              data = json.load(f)
                              if isinstance(data, list):
                                        merge_file.extend(data)
          output_merge_dir = BASE_DIR / "data_merge"
          output_merge_dir.mkdir(exist_ok=True, parents=True)
          with (output_merge_dir / "merge_comments_1.json").open("w", encoding="utf-8") as merge_json:
                    json.dump(merge_file, merge_json, indent=3, ensure_ascii=False)
data_file_merge(merged_json)