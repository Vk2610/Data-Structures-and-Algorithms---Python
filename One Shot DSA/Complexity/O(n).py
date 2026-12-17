def find_paper(papers, name):
  for paper in papers:
    if paper == name:
      return True
  return False

paper = ["Paper1", "Paper2", "Paper3", "Paper4", "Paper5"]
name_to_find = "Paper3"

if find_paper(paper, name_to_find):
  print(f"{name_to_find} found in the list.")
else:
  print(f"{name_to_find} not found in the list.")