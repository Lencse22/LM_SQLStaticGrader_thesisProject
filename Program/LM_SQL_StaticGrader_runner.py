# -*- coding: utf-8 -*-

"""Importálja a szükséges könyvtárakat."""
import LM_SQL_StaticGrader_library as sql
import pandas as pd 
import os
import time

"""Input és output fájlok nevei. Módosítható a kívánt fájlok nevére."""
input_folder = 'Student' 
output_file_scores = 'Scores_1.xlsx'
output_file_time = 'execution_time.txt'

"""Időmérés kezdete."""
start_time = time.time()


"""Egy mappa összes fájlját beolvassa, és egy szótárba helyezi, ahol a kulcs a fájlnév,
az érték pedig a fájl tartalma, felosztva dupla új sorok mentén."""
def file_into_dict(folder):
    dictonary = {}
    for file_name in os.listdir(folder):
        file_path = os.path.join(folder, file_name)
        if os.path.isfile(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                dictonary[file_name] = f.read().split("\n\n")
    return dictonary


"""Beolvassa a diákok fájljait."""
base_dir = os.path.dirname(__file__)
folder = os.path.join(base_dir,input_folder)
students_files = file_into_dict(folder)

"""Beolvassa a megoldás fájlt."""
solution_path = os.path.join(base_dir, "Solution.sql")
with open(solution_path, 'r', encoding='utf-8') as f:
    Solution = [q for q in f.read().split("\n\n") if q.strip()]


"""Diákok lekérdezéseinek előkészítése."""
students = {}
for key, value in students_files.items():
    filtered = [v for v in value if v.strip()]
    students[key.split('.')[0]] = filtered

"""Diákok lekérdezéseinek Query objektumokká alakítása."""
student_queries = {}
for key, value in students.items():
    query_list = []
    for query in value:
        qobj = sql.Query(query.strip())
        query_list.append(qobj)
    student_queries[key] = query_list

"""Megoldás lekérdezéseinek Query objektumokká alakítása."""
solution_queries = [sql.Query(query.strip()) for query in Solution]

"""Diákok lekérdezéseinek összehasonlítása a megoldással, és eredmények gyűjtése."""
output_rows = []
task_count = len(solution_queries)
for student_code, queries in student_queries.items():
    row = {'StudentCode': student_code}
    for i, sol_q in enumerate(solution_queries):
        if i < len(queries):
            try:
                logical_errors, syntax_errors, pct = sql.compare_queries(sol_q, queries[i])
            except Exception as e:
                """Hiba esetén. Viszadja az Exception üzenetet."""
                logical_errors = [["Exception", str(e), "Query"]]
                syntax_errors = []
                pct = 0
        else:
            """Hiányzó beadás esetén."""
            logical_errors = [["Missing", "Query", "Task"]]
            syntax_errors = []
            pct = 0
        logical_errors_str = ';'.join([','.join(str(el) for el in inner) for inner in logical_errors]) if logical_errors else ''
        syntax_errors_str = ';'.join([','.join(str(el) for el in inner) for inner in syntax_errors]) if syntax_errors else ''
        row[f'LogicalErrors_{i+1}'] = logical_errors_str
        row[f'SyntaxErrors_{i+1}'] = syntax_errors_str
        row[f'Score_{i+1}'] = round(pct,4)
        
    """Pontszámok gyűjtése a beadott feladatokra."""
    scores = [row[f'Score_{i+1}'] for i in range(task_count)]
    
    """Átlag pontszám kiszámítása a beadott feladatokra."""
    row['AverageScore'] = round(sum(scores)/task_count,4) if task_count else 0
    
    """Sor hozzáadása az eredmény táblázathoz."""
    output_rows.append(row)

"""Eredmények mentése Excel fájlba."""
output_df = pd.DataFrame(output_rows)
output_df.to_excel(output_file_scores, index=False)

"""Mérés vége és idő kiírása fájlba."""
end_time = time.time()
execution_time = end_time - start_time
with open(output_file_time, 'w') as f:
    f.write(f"Execution time: {execution_time:.2f} seconds")