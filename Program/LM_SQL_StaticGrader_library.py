# -*- coding: utf-8 -*-


def replace_string(text, from_text=None, to_text=None, replace_with="", from_index=0, to_index=0):
    """Segéd függvény egy szövegrész helyettesítésére adott indexek vagy keresőszövegek alapján.
    Kommentek eltávolításához, kulcsszavak, opperátorok, aggregáló függvények javításhoz, 
    és az aliasok visszavonásához használható. Továbbfejlesztési lehetőség: regex támogatás hozzáadása,
    és más függvények javításához való felhasználás.
    """
    try:
        if from_index == 0 and from_text is not None:
            found_from = text.find(from_text)
            if found_from == -1:
                return text
            from_index = found_from
        if to_index == 0:
            if to_text is not None:
                search_start = from_index if from_index >= 0 else 0
                rel = text.find(to_text, search_start)
                if rel != -1:
                    to_index = rel + len(to_text)
                else:
                    to_index = len(text)
            else:
                to_index = len(text)
        return text[:from_index].strip() + replace_with + text[to_index:].strip()
    except ValueError:
        return text

def del_comments(query):
    """Kitörli a SQL kommenteket (sor -- és blokk /* */) T-SQL kompatibilis módon.
    Kezeli a string literálokat ('') és a beágyazott blokk kommenteket.
    Ez fontos, hogy a kommentek ne zavarják a szintaxis ellenőrzést, és a tokenizálást folyamatát."""
    output = []
    i = 0
    n = len(query)
    in_string = False
    quote_char = "'"
    
    in_line_comment = False
    in_block_comment = False
    block_comment_depth = 0
    
    while i < n:
        char = query[i]
        next_char = query[i+1] if i + 1 < n else ''
        
        # 1. Szöveg literálok kezelése
        if in_string:
            if char == quote_char:
                if next_char == quote_char:
                    output.append(char)
                    output.append(next_char)
                    i += 2
                    continue
                else:
                    in_string = False
            output.append(char)
            i += 1
            continue
            
        # 2. Sor kommentek kezelése
        if in_line_comment:
            if char == '\n':
                in_line_comment = False
                output.append(char)
            i += 1
            continue
            
        # 3. Blokk kommentek kezelése (beágyazást támogat)
        if in_block_comment:
            if char == '/' and next_char == '*':
                block_comment_depth += 1
                i += 2
            elif char == '*' and next_char == '/':
                block_comment_depth -= 1
                if block_comment_depth == 0:
                    in_block_comment = False
                    output.append(' ')
                i += 2
            else:
                i += 1
            continue
            
        # 4. Normál állapot
        if char == quote_char:
            in_string = True
            output.append(char)
            i += 1
            continue
            
        if char == '-' and next_char == '-':
            in_line_comment = True
            i += 2
            continue
            
        if char == '/' and next_char == '*':
            in_block_comment = True
            block_comment_depth = 1
            i += 2
            continue
            
        output.append(char)
        i += 1
        
    return "".join(output).strip()

def levenshtein_distance(s1, s2):
    """Kiszámolja a Levenshtein távolságot két string között.
    Az elírt kulcsszavak, opperátorok és aggregáló függvények kereséséhez/javításhoz használható."""
    len1, len2 = len(s1), len(s2)
    dp = [[0]*(len2+1) for _ in range(len1+1)]
    
    for i in range(len1+1):
        dp[i][0] = i
    for j in range(len2+1):
        dp[0][j] = j
    
    for i in range(1, len1+1):
        for j in range(1, len2+1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],    
                    dp[i][j-1],    
                    dp[i-1][j-1]   
                )
    return dp[len1][len2]


def look_up_similar_words(text, look_up_word, max_deviation=2):
    """Az elírt szavakat keresi egy szövegben a Levenshtein távolság alapján.
    Alapvetően 2 karakter eltérésig keresi a hasonló szavakat, hosszabb szavaknál ez növelhető.
    Rövidebbek esetén csökkenthető egyre. 
    Az elírt kulcsszavak, opperátorok és aggregáló függvények kereséséhez/javításhoz használható."""
    rows = text.replace(".", "").split("\n")
    rows_words = []
    for row in rows:
        rows_words.append(row.split())
    findings = []
    for row in rows_words:
        for word in row:
            distance = levenshtein_distance(word.lower(), look_up_word.lower())
            if distance <= max_deviation and distance > 0:
                findings.append([look_up_word, word, rows_words.index(row)+1,row.index(word)+1])
    if findings==[]:
        return
    return findings


def add_missing_spaces(query):
    """Átformázza a lekérdezést úgy, hogy biztosítja a hiányzó szóközöket az operátorok körül.
    Ez elősegíti a helyes tokenizálást és a szintaxis ellenőrzést, 
    eslősorban a kulcsszavak és opperátorok javításához."""
    Space = ["=","+","<",">",","]
    SpaceAfter  ="("
    SapceBefore = ")"
    querylenght = len(query)
    i=0
    while i<=querylenght-1:
        if query[i] in Space or query[i]==SapceBefore:
            if query[i-1]!=" ":
                query = query[:i]+" "+query[i:]
                querylenght = len(query)
                i=0
        if query[i] in Space or query[i]==SpaceAfter:
            if query[i+1]!=" ":
                query = query[:i+1]+" "+query[i+1:]
                querylenght = len(query)
                i=0
        i+=1
    return query

def correct_keywords(query):
    """Javítja a SQL kulcsszavakat a lekérdezésben.
    Keresi az elírt kulcsszavakat a Levenshtein távolság alapján, és jelentést készít róluk.
    Továbbá ellenőrzi a kulcsszavak helyes sorrendjét is, és ezt is javítja és jelenti.
    """
    keywords = ["SELECT", "FROM", "WHERE", "GROUP", "HAVING", "ORDER"]
    syntax_errors = []
    clause_positions = {}
    query = add_missing_spaces(query)

    # Case correction loop: Ensure keywords are Uppercase
    for keyword in keywords:
        lower_query = query.lower()
        lower_kw = keyword.lower()
        start = 0
        while True:
            idx = lower_query.find(lower_kw, start)
            if idx == -1:
                break
            # Check boundaries to ensure we match whole words
            char_before = query[idx-1] if idx > 0 else ' '
            char_after = query[idx+len(keyword)] if idx+len(keyword) < len(query) else ' '
            
            if not char_before.isalnum() and char_before != '_' and \
               not char_after.isalnum() and char_after != '_':
                # Only replace if casing is different
                if query[idx:idx+len(keyword)] != keyword:
                    query = query[:idx] + keyword + query[idx+len(keyword):]
            start = idx + len(keyword)

    for keyword in keywords:
        if keyword in query:
            clause_positions[keyword] = query.find(keyword)
        findings = look_up_similar_words(query, keyword)
        if findings:
            for finding in findings:
                syntax_errors.append(finding)
                query = replace_string(query, finding[1], " ", "\n" + finding[0] + " ")
    query = query.strip()
    positions = [pos for kw, pos in sorted(clause_positions.items(), key=lambda x: keywords.index(x[0]))]
    if positions != sorted(positions):
        for kw in clause_positions.keys():
            syntax_errors.append(["Wrong Order", kw, "Query"])
    return query, syntax_errors

def split_to_clauses(query, query_keywords):
    """A lekérdezést kulcsszavak mentén feldarabolja klauzulákra.
    Az adott kulcsszavak pozíciói alapján kivágja a hozzájuk tartozó részeket,
    és egy szótárban tárolja őket kulcsszó-klauzula párosként.
    Ezáltal a további feldolgozás egyszerűbbé válik.
    T-SQL kompatibilis: figyelembe veszi a stringeket, zárójeleket és határolókat."""
    keyword_clauses = {}
    found_positions = {}
    
    n = len(query)
    i = 0
    
    in_string = False
    in_identifier_bracket = False # []
    in_identifier_quote = False # ""
    paren_depth = 0
    
    # We look for these specific keywords if they are in the input list
    target_keywords = set(query_keywords)
    
    while i < n:
        char = query[i]
        
        # 1. Handle 'String'
        if in_string:
            if char == "'":
                if i + 1 < n and query[i+1] == "'":
                    i += 2
                    continue
                in_string = False
            i += 1
            continue
            
        # 2. Handle [Identifier]
        if in_identifier_bracket:
            if char == ']':
                in_identifier_bracket = False
            i += 1
            continue

        # 3. Handle "Identifier"
        if in_identifier_quote:
            if char == '"':
                if i + 1 < n and query[i+1] == '"': # Escaped double quote
                    i += 2
                    continue
                in_identifier_quote = False
            i += 1
            continue
            
        # 4. Start delimiters
        if char == "'":
            in_string = True
            i += 1
            continue
        if char == '[':
            in_identifier_bracket = True
            i += 1
            continue
        if char == '"':
            in_identifier_quote = True
            i += 1
            continue
            
        # 5. Parentheses
        if char == '(':
            paren_depth += 1
            i += 1
            continue
        if char == ')':
            if paren_depth > 0:
                paren_depth -= 1
            i += 1
            continue
            
        # 6. Check Keywords (only at top level)
        if paren_depth == 0:
            matched_kw = None
            for kw in target_keywords:
                if kw in found_positions:
                    continue # Already found this clause
                
                # Check match
                if query[i:i+len(kw)] == kw:
                    # Check boundaries
                    # Start
                    if i > 0:
                        prev = query[i-1]
                        if prev.isalnum() or prev == '_':
                            continue
                    # End
                    if i + len(kw) < n:
                        nxt = query[i+len(kw)]
                        if nxt.isalnum() or nxt == '_':
                            continue
                    
                    matched_kw = kw
                    break
            
            if matched_kw:
                found_positions[matched_kw] = i
                i += len(matched_kw)
                continue
        
        i += 1

    # Sort by position
    sorted_positions = sorted(found_positions.items(), key=lambda x: x[1])
    
    for idx, (kw, pos) in enumerate(sorted_positions):
        start = pos + len(kw)
        
        if idx + 1 < len(sorted_positions):
            end = sorted_positions[idx+1][1]
        else:
            end = len(query)
            
        keyword_clauses[kw] = query[start:end].strip()
        
    return keyword_clauses


def check_query(query_keywords):
    """Ellenőrzi, hogy a lekérdezés tartalmazza-e a szükséges kulcsszavakat.
    Ha hiányoznak kulcsszavak, akkor False értéket ad vissza.
    És csak akkor tér vissza True-val, ha a szükséges kulcsszavak megvannak.
    False esetén a további feldolgozás nem folytatható.
    Továbbfejlesztési lehetőség: más alnyelvek ellenőrzése is hozzáadható."""
    if ("SELECT" in query_keywords) and ("FROM" in query_keywords):
        return True
    else:
        return False
    
def remove_unnecessary_spaces(query): 
    """Normalizálja a lekérdezést úgy, hogy eltávolítja a felesleges szóközöket az operátorok körül.
    Ez elősegíti a helyes tokenizálást és a szintaxis ellenőrzést.
    Használja a replace_string függvényt."""
    noSpace = ["=","+","<",">",","]
    noSpaceAfter  ="("
    noSapceBefore = ")"
    querylenght = len(query)
    i=0
    while i<=querylenght-2:
        if query[i] in noSpace or query[i]==noSapceBefore:
            if query[i-1]==" ":
                query = query[:i-1]+query[i:]
                querylenght = len(query)
                i=0
        if query[i] in noSpace or query[i]==noSpaceAfter:
            if query[i+1]==" ":
                query = query[:i+1]+query[i+2:]
                querylenght = len(query)
                i=0
        i+=1
    return query

def parse_logical_clause(clause_text):
    """A WHERE vagy HAVING klauzulák logikai kifejezéseit elemzi.
    Visszaad egy strukturált reprezentációt a kifejezésről,
    amely figyelembe veszi az operátorokat és a zárójeleket."""
    if not clause_text or not isinstance(clause_text, str):
        return []
    text = clause_text.strip()

    operators = {"=", "!=", "<>", "<", "<=", ">", ">=", "LIKE"}
    invert_map = {
        "<": ">", "<=": ">=", ">": "<", ">=": "<=", "=": "=", "!=": "!=", "<>": "<>", "LIKE": "LIKE"
    }

    def is_identifier(tok):
        """Ellenőrzi, hogy egy token érvényes azonosító-e (oszlop vagy tábla név).
         Azonosítók betűvel vagy aláhúzással kezdődnek, és csak betűket, számokat, aláhúzásokat vagy pontokat tartalmaznak."""
        if not tok:
            return False
        elif (tok.startswith('"') and tok.endswith('"')) or (tok.startswith('[') and tok.endswith(']')):
            return True
        elif tok[0].isalpha() or tok[0] == '_':
            return all(c.isalnum() or c == '_' or c == '.' for c in tok)
        return False

    def is_number(tok):
        """Ellenőrzi, hogy egy token szám-e (egész vagy lebegőpontos).
         Számok számjegyekből és opcionálisan egy tizedes pontból állnak."""
        try:
            float(tok)
            return True
        except Exception:
            return False

    def is_string(tok):
        """Ellenőrzi, hogy egy token karakterlánc szöveg-e.
         Karakterláncok idézőjelek között vannak (egyszeres vagy dupla)."""
        return (tok.startswith("'") and tok.endswith("'"))

    def tokenize(s):
        """Tokenizálja a klauzula szövegét operátorok, zárójelek és egyéb elemek szerint.
         Visszaad egy tokenekből álló listát."""
        tokens = []
        i = 0
        n = len(s)
        while i < n:
            c = s[i]
            if c.isspace():
                i += 1
                continue
            if c in '()':
                tokens.append(c)
                i += 1
                continue
            if c == "[":
                start = i
                i += 1
                while i < n and s[i] != "]":
                    i += 1
                if i < n:
                    i += 1
                tokens.append(s[start:i])
                continue
            if c == '"':
                start = i
                i += 1
                while i < n and s[i] != '"':
                    i += 1
                if i < n:
                    i += 1
                tokens.append(s[start:i])
                continue
            if c == "'":
                start = i
                i += 1
                while i < n and s[i] != "'":
                    i += 1
                if i < n:
                    i += 1
                tokens.append(s[start:i])
                continue
            two = s[i:i+2]
            three = s[i:i+4].upper()
            if three == "LIKE" and (i+4 == len(s) or s[i+4].isspace()):
                tokens.append("LIKE")
                i += 4
                continue
            if two in ("!=", "<>", "<=", ">="):
                tokens.append(two)
                i += 2
                continue
            if c in "=<>":
                tokens.append(c)
                i += 1
                continue
            start = i
            while i < n and not s[i].isspace() and s[i] not in "()=<>,'\"[]":
                i += 1
            tokens.append(s[start:i])
            
        merged = []
        for t in tokens:
            tu = t.upper()
            if tu in ("AND", "OR"):
                merged.append(tu)
            else:
                merged.append(t)
        return merged

    toks = tokenize(text)
    pos = 0

    def peek():
        """Visszaadja a következő tokent anélkül, hogy előre lépne."""
        return toks[pos] if pos < len(toks) else None

    def consume(expected=None):
        """Fogyasztja a következő tokent, és előre lép. Ha meg van adva egy várt token, ellenőrzi, hogy az egyezik-e."""
        nonlocal pos
        t = peek()
        if expected and t != expected:
            return None
        pos += 1
        return t

    def invert_if_swapped(op):
        """Inverziót ad vissza, ha az operátor meg van cserélve."""
        return invert_map.get(op, op)

    def canonical_compare(left, op, right):
        """Visszaad egy kanonikus formátumot egy összehasonlító kifejezéshez.
         Az oszlopokat és konstansokat helyes sorrendbe rendezi az összehasonlításhoz."""
        left_is_col = is_identifier(left)
        right_is_col = is_identifier(right)
        left_is_const = is_number(left) or is_string(left)
        right_is_const = is_number(right) or is_string(right)
        if left_is_col and right_is_col:
            if left.lower() <= right.lower():
                return [left, right, op, "EXPR"]
            else:
                return [right, left, invert_if_swapped(op), "EXPR"]
        if left_is_col and (right_is_const or right_is_col):
            return [left, right, op, "EXPR"]
        if right_is_col and (left_is_const or left_is_col):
            return [right, left, invert_if_swapped(op), "EXPR"]
        return [left, right, op, "EXPR"]

    def parse_primary():
        """Elemzi az elsődleges kifejezést, amely lehet zárójelben lévő kifejezés vagy összehasonlító kifejezés.
         Visszaadja a kifejezés strukturált reprezentációját."""
        token = peek()
        if token == '(':
            consume('(')
            expr = parse_expression()
            consume(')')
            return expr
        left = consume()
        if left is None:
            return []
        nxt = peek()
        if nxt and nxt.upper() in operators:
            op = consume()
            right = consume()
            return canonical_compare(left, op.upper(), right)
        if nxt and nxt.upper() == 'LIKE':
            op = consume()
            right = consume()
            return canonical_compare(left, op.upper(), right)
        return [left, None, None, "EXPR"]

    def parse_expression():
        """Elemzi a teljes logikai kifejezést, kezelve az AND és OR operátorokat.
        Visszaadja a kifejezés strukturált reprezentációját."""
        elements = [parse_primary()]
        while True:
            tok = peek()
            if tok in ("AND", "OR"):
                logic = consume()
                rhs = parse_primary()
                elements.append(logic)
                elements.append(rhs)
            else:
                break
        return elements

    parsed = parse_expression()
    return parsed

"""A segédlekérdezések ebben a verzióban nincsenek kezelve.
Ez továbbfejlesztési lehetőség lehet a jövőben."""
## def subquery(query): 
##     subqueries = set()
##     if query.count("SELECT")>=2:
##         while query.count("SELECT")>=2:
##             start_subquery=query[query.index("SELECT")+len("SELECT"):].index("SELECT")+len("SELECT")
##             querylenght = len(query)
##             next_paranthesis = False
##             for i in range(start_subquery+1,querylenght):
##                 if query[i] == "(":
##                     next_paranthesis = True
##                 elif next_paranthesis and query[i] == ")":
##                     next_paranthesis = False
##                     continue
##                 elif next_paranthesis==False and query[i] == ")":
##                     end_subquery = i
##                     break
##             subqueries.add(query[start_subquery:end_subquery])
##             query = replace_string(query,replace_with="subquery"+str(len(subqueries)), from_index=start_subquery, to_index=end_subquery)
##         return query, subqueries
##     else:
##         return query,[]
def subquery(query):
    """Nem történik kezelés a segédlekérdezésekkel ebben a verzióban."""
    return query, []

def correct_operators(clause, keyword, syntax_errors, operators, max_deviation=1): 
    """Javítja az operátorokat egy adott klauzulában."""
    for operator in operators:
        findings = look_up_similar_words(clause, operator, max_deviation=max_deviation)
        if findings:
            for finding in findings:
                finding[2] = keyword
                syntax_errors.append(finding)
                clause = replace_string(clause, finding[1], " ", " " + finding[0] + " ")
    clause = clause.strip()
    return clause, syntax_errors


def correct_clauses(keyword_clauses, syntax_errors):
    """Klauzulánként javítja az operátorokat és ellenőrzi a kötelező elemeket.
    Használja a correct_operators függvényt az egyes klauzulák javításához."""
    
    aggregates = ["COUNT", "SUM", "AVG", "MIN", "MAX"]

    for keyword in keyword_clauses.keys():
        clause_text = keyword_clauses[keyword]
        
        if keyword == "SELECT":
            possible_operators = ["TOP", "DISTINCT"] + aggregates
            clause_text, syntax_errors = correct_operators(clause_text, keyword, syntax_errors, possible_operators)
            keyword_clauses[keyword] = clause_text
            
        elif keyword == "FROM":
            possible_operators = ["JOIN", "INNER", "LEFT", "CROSS", "FULL", "RIGHT", "ON"]
            clause_text, syntax_errors = correct_operators(clause_text, keyword, syntax_errors, possible_operators)
            keyword_clauses[keyword] = clause_text
            
        elif keyword == "WHERE":
            possible_operators = ["AND", "NOT", "LIKE", "BETWEEN", "OR", "IN", "IS", "NULL"]
            clause_text, syntax_errors = correct_operators(clause_text, keyword, syntax_errors, possible_operators)
            keyword_clauses[keyword] = clause_text
            
        elif keyword == "GROUP":
            mandatory_first_word = "BY"
            # Robust check for BY (case insensitive)
            if clause_text.strip().upper().startswith(mandatory_first_word):
                # Remove BY (and potential following spaces)
                idx = clause_text.upper().find(mandatory_first_word)
                clause_text = clause_text[idx+len(mandatory_first_word):].strip()
            else:
                syntax_errors.append([mandatory_first_word, "MISSING", keyword, 1])
            keyword_clauses[keyword] = clause_text
            
        elif keyword == "HAVING":
            possible_operators = ["AND", "NOT", "LIKE", "BETWEEN", "OR", "IN"] + aggregates
            clause_text, syntax_errors = correct_operators(clause_text, keyword, syntax_errors, possible_operators)
            keyword_clauses[keyword] = clause_text
            
        elif keyword == "ORDER":
            mandatory_first_word = "BY"
            if clause_text.strip().upper().startswith(mandatory_first_word):
                idx = clause_text.upper().find(mandatory_first_word)
                clause_text = clause_text[idx+len(mandatory_first_word):].strip()
            else:
                syntax_errors.append([mandatory_first_word, "MISSING", keyword, 1])
            
            possible_operators = ["ASC", "DESC"]
            clause_text, syntax_errors = correct_operators(clause_text, keyword, syntax_errors, possible_operators)
            keyword_clauses[keyword] = clause_text
            
    return keyword_clauses, syntax_errors



def alias(query):
    """Visszavonja a tábla aliasokat a lekérdezésben.
    Keresi a tábla definíciókat a FROM és JOIN klauzulákban.
    Ha talál aliast (pl. 'Table AS T' vagy 'Table T'), akkor a lekérdezés többi részében
    kicseréli a 'T.' hivatkozásokat 'Table.'-re.
    Ez elősegíti a táblanevek egységes kezelését."""
    
    # 1. Tokenizálás a biztonságos elemzéshez
    def get_tokens(q):
        tokens = []
        i = 0
        n = len(q)
        while i < n:
            if q[i].isspace():
                i += 1
                continue
            if q[i] == "'": # String
                start = i
                i += 1
                while i < n:
                    if q[i] == "'" and i+1 < n and q[i+1] == "'": i += 2; continue
                    if q[i] == "'": i += 1; break
                    i += 1
                tokens.append(q[start:i])
                continue
            if q[i] in "[],.()=<>!": # Delimiters
                tokens.append(q[i])
                i += 1
                continue
            start = i # Word
            while i < n and not q[i].isspace() and q[i] not in "[],.()=<>!'":
                i += 1
            tokens.append(q[start:i])
        return tokens

    tokens = get_tokens(query)
    aliases = {} 
    
    # 2. Aliasok gyűjtése (FROM/JOIN)
    i = 0
    while i < len(tokens):
        tok = tokens[i].upper()
        if tok in ("FROM", "JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS"):
            # Skip JOIN keywords
            while i < len(tokens) and tokens[i].upper() in ("FROM", "JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS"):
                i += 1
            if i >= len(tokens): break
            
            table_name = tokens[i]
            i += 1
            if i >= len(tokens): break
            
            # Check for Alias
            next_tok = tokens[i]
            if next_tok.upper() == "AS":
                if i + 1 < len(tokens):
                    alias_name = tokens[i+1]
                    aliases[alias_name] = table_name
                    i += 2
            elif next_tok not in (",", "WHERE", "GROUP", "HAVING", "ORDER", "ON", "JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS", "UNION", ")"):
                aliases[next_tok] = table_name
                i += 1
        else:
            i += 1

    if not aliases:
        return query

    # 3. Alias hivatkozások cseréje (T. -> Table.)
    # String építés karakterenként, hogy a formázás megmaradjon
    new_query = []
    i = 0
    n = len(query)
    while i < n:
        # String literálok átugrása
        if query[i] == "'":
            start = i
            i += 1
            while i < n:
                if query[i] == "'" and i+1 < n and query[i+1] == "'": i += 2; continue
                if query[i] == "'": i += 1; break
                i += 1
            new_query.append(query[start:i])
            continue
            
        # Azonosítók keresése
        if query[i].isalnum() or query[i] in "_[":
            start = i
            if query[i] == '[':
                while i < n and query[i] != ']': i += 1
                if i < n: i += 1
            else:
                while i < n and (query[i].isalnum() or query[i] == '_'): i += 1
            
            word = query[start:i]
            
            # Ha pont követi, akkor ez egy tábla hivatkozás lehet
            if i < n and query[i] == '.':
                clean_word = word.strip("[]")
                replacement = None
                for al, real in aliases.items():
                    if al.strip("[]").upper() == clean_word.upper():
                        replacement = real
                        break
                
                if replacement:
                    new_query.append(replacement)
                else:
                    new_query.append(word)
            else:
                new_query.append(word)
            continue
            
        new_query.append(query[i])
        i += 1
        
    return "".join(new_query)

def get_query_keywords(query):
    """ Visszaadja a lekérdezésben található kulcsszavak listáját.
    T-SQL kompatibilis: figyelembe veszi a stringeket, zárójeleket és határolókat.
    Csak a legfelső szintű kulcsszavakat adja vissza (subquery-k kulcsszavait nem).
    """
    keywords = ["SELECT", "FROM", "WHERE", "GROUP", "HAVING", "ORDER"]
    found_keywords = set()
    
    n = len(query)
    i = 0
    
    in_string = False
    in_identifier_bracket = False # []
    in_identifier_quote = False # ""
    paren_depth = 0
    
    while i < n:
        char = query[i]
        
        # 1. Handle 'String'
        if in_string:
            if char == "'":
                if i + 1 < n and query[i+1] == "'":
                    i += 2
                    continue
                in_string = False
            i += 1
            continue
            
        # 2. Handle [Identifier]
        if in_identifier_bracket:
            if char == ']':
                in_identifier_bracket = False
            i += 1
            continue

        # 3. Handle "Identifier"
        if in_identifier_quote:
            if char == '"':
                if i + 1 < n and query[i+1] == '"': # Escaped double quote
                    i += 2
                    continue
                in_identifier_quote = False
            i += 1
            continue
            
        # 4. Start delimiters
        if char == "'":
            in_string = True
            i += 1
            continue
        if char == '[':
            in_identifier_bracket = True
            i += 1
            continue
        if char == '"':
            in_identifier_quote = True
            i += 1
            continue
            
        # 5. Parentheses
        if char == '(':
            paren_depth += 1
            i += 1
            continue
        if char == ')':
            if paren_depth > 0:
                paren_depth -= 1
            i += 1
            continue
            
        # 6. Check Keywords (only at top level)
        if paren_depth == 0:
            for kw in keywords:
                if kw in found_keywords:
                    continue
                
                if query[i:i+len(kw)] == kw:
                    # Check boundaries
                    # Start
                    if i > 0:
                        prev = query[i-1]
                        if prev.isalnum() or prev == '_':
                            continue
                    # End
                    if i + len(kw) < n:
                        nxt = query[i+len(kw)]
                        if nxt.isalnum() or nxt == '_':
                            continue
                    
                    found_keywords.add(kw)
                    # Don't break here, in case keywords overlap (unlikely for this set but good practice)
        
        i += 1
        
    # Return in standard order
    return [kw for kw in keywords if kw in found_keywords]
    
def process_query_syntax(query):
    """Végrehajtja a lekérdezés szintaxis ellenőrzését és előkészítését.
    1. Eltávolítja a kommenteket.
    2. Javítja a kulcsszavakat és ellenőrzi a sorrendet.
    3. Normalizálja a lekérdezést.
    4. Kezeli a segédlekérdezéseket.
    5. Visszaadja a szintaxis hibákat, kulcsszó-klauzula párokat, segédlekérdezéseket és a normalizált lekérdezést.
    """
    if not query:
        return [], {}, [], "" 
    query = query.strip()
    while query.endswith(';'):
        query = query[:-1].strip()
    query = del_comments(query)
    query, syntax_errors = correct_keywords(query)
    query_keywords = get_query_keywords(query)
    if not check_query(query_keywords):
        return syntax_errors, {}, [], query
    query = remove_unnecessary_spaces(query)
    query, subqueries = subquery(query)
    query_keywords = get_query_keywords(query)
    query = alias(query)
    query = remove_unnecessary_spaces(query)
    keyword_clauses = split_to_clauses(query, query_keywords)
    keyword_clauses, syntax_errors = correct_clauses(keyword_clauses, syntax_errors)
    return syntax_errors, keyword_clauses, subqueries, query

def compare_lists(list1, list2):
    """Összehasonlít két listát, és visszaadja a különbségeket.
    Visszaad három listát:
    1. Azok az elemek, amelyek csak az első listában vannak.
    2. Azok az elemek, amelyek csak a második listában vannak.
    3. Azok az elemek, amelyek mindkét listában szerepelnek, de eltérő sorrendben.
    A belső listákat tuple-ökké alakítja a hash-elhetőség érdekében."""
    def make_hashable(item):
        """Átalakítja a listákat tuple-ökké a hash-elhetőség érdekében.
        Rekurzívan kezeli a beágyazott listákat is."""
        if isinstance(item, list):
            return tuple(make_hashable(i) for i in item)
        return item

    def count_elements(lst):
        """Megszámolja az elemek előfordulását egy listában.
        Visszaad egy szótárat, ahol a kulcsok az elemek, az értékek pedig az előfordulások száma."""
        counts = {}
        for item in lst:
            h_item = make_hashable(item)
            counts[h_item] = counts.get(h_item, 0) + 1
        return counts

    count1 = count_elements(list1)
    count2 = count_elements(list2)
    
    only_in_list1 = []
    only_in_list2 = []
    
    all_keys = set(count1.keys()) | set(count2.keys())
    
    for key in all_keys:
        diff = count1.get(key, 0) - count2.get(key, 0)
        if diff > 0:
            only_in_list1.extend([key] * diff)
        elif diff < 0:
            only_in_list2.extend([key] * (-diff))
            
    list1_hashable = [make_hashable(x) for x in list1]
    list2_hashable = [make_hashable(x) for x in list2]
    
    common_elements = set(list1_hashable) & set(list2_hashable)
    order_differences = []
    
    for elem in common_elements:
        indices1 = [i for i, x in enumerate(list1_hashable) if x == elem]
        indices2 = [i for i, x in enumerate(list2_hashable) if x == elem]
        if indices1 != indices2:
            order_differences.append((elem, indices1, indices2))
            
    return only_in_list1, only_in_list2, order_differences


def compare_clauses(solution_clause, student_clause, clause_keyword, logical_errors):
    """Összehasonlít egy adott klauzulát a megoldás és a diák lekérdezése között.
    Ha eltérések vannak, hozzáadja azokat a logikai hibák listájához.
    Különböző klauzulák esetén eltérő összehasonlítási logikát alkalmaz."""
    if student_clause != []:
        if solution_clause != student_clause:
            if clause_keyword == "FROM":
                return logical_errors
            elif clause_keyword in ("WHERE", "HAVING"):
                missing, redundant, wrong_order = compare_lists(solution_clause, student_clause)
                for missing_element in missing:
                    logical_errors.append(["Missing", missing_element, clause_keyword])
                for redundant_element in redundant:
                    logical_errors.append(["Redundant", redundant_element, clause_keyword])
            else:
                missing, redundant, wrong_order = compare_lists(solution_clause, student_clause)
                for missing_element in missing:
                    logical_errors.append(["Missing", missing_element, clause_keyword])
                for redundant_element in redundant:
                    logical_errors.append(["Redundant", redundant_element, clause_keyword])
                for wrong_order_element in wrong_order:
                    logical_errors.append(["Wrong_Order", wrong_order_element, clause_keyword])
    else:
        for item in solution_clause:
            logical_errors.append(["Missing", item, clause_keyword])
        logical_errors.append(["Missing", clause_keyword, "Query"])
    return logical_errors


def compare_queries(solution, student):
    """Összehasonlítja a megoldás és a diák lekérdezését.
    Visszaadja a logikai hibák, szintaxis hibák listáját, és a diák pontszámának százalékos arányát.
    Használja a compare_clauses függvényt az egyes klauzulák összehasonlításához."""
    logical_errors = []
    syntax_errors = student.syntax_errors
    max_score = solution.max_score
    student_score = max_score
    
    def syntax_score(syntax_errors, max_score):
        """Számolja a szintaxis hibák miatti pontlevonást.
         Minden hiba 0.4 pont levonást jelent, de a levonás nem haladhatja meg a maximális pontszám 25%-át."""
        if not max_score:
            return 0
        penalty = len(syntax_errors) * 0.4
        cap = max_score * 0.25
        return min(penalty, cap)

    if solution.cleaned_query == student.cleaned_query:
        syntax_subtraction = syntax_score(syntax_errors, max_score)
    else:
        for key, solution_clause in solution.clauses.items():
            if key in student.clauses.keys():
                student_clause = student.clauses[key]
                logical_errors = compare_clauses(solution_clause, student_clause, key, logical_errors)
            else:
                logical_errors.append(["Missing Clause", key, "Query"])
                if isinstance(solution_clause, list):
                    for element in solution_clause:
                        if isinstance(element, list):
                             logical_errors.append(["Missing", str(element), key])
                        else:
                             logical_errors.append(["Missing", element, key])
                else:
                     logical_errors.append(["Missing", solution_clause, key])

        if "FROM" in student.clauses:
            for sp_join in solution.joins:
                matched = False
                for st_join in student.joins:
                    if sp_join == st_join:
                        matched = True
                        break
                    sp_type = sp_join[3].upper()
                    st_type = st_join[3].upper()
                    is_sp_inner = "INNER" in sp_type or sp_type.strip() == "JOIN"
                    is_st_inner = "INNER" in st_type or st_type.strip() == "JOIN"
                    
                    if is_sp_inner and is_st_inner:
                        if (sp_join[0] == st_join[1] and 
                            sp_join[1] == st_join[0] and 
                            sp_join[2] == st_join[2]):
                            matched = True
                            break
                
                if not matched:
                    logical_errors.append(["Join Mismatch", f"{sp_join[3]} {sp_join[0]}-{sp_join[1]}", "FROM"])

    """Számolja a logikai és szintaxis hibák miatti pontlevonást."""
    logical_subtraction = len(logical_errors)
    syntax_subtraction = syntax_score(syntax_errors, max_score)
    
    """Levont pontok a diák pontszámából."""
    student_score = student_score - syntax_subtraction - logical_subtraction
    
    """Számolja a diák pontszámának százalékos arányát a maximális pontszámhoz képest."""
    student_score_percentage = student_score / max_score if max_score > 0 else 0
    
    """A 20%-os küszöbérték alatti pontszámokat nullára állítja."""
    if student_score_percentage <= 0.2:
        student_score_percentage = 0
        
    return logical_errors, syntax_errors, student_score_percentage

class Query:
    """Lekérdezés osztály a SQL lekérdezés feldolgozásához és elemzéséhez.
    Feladata a lekérdezés szintaxisának ellenőrzése, klauzulák feldolgozása,
    táblák, oszlopok és csatlakozások gyűjtése, valamint a maximális pontszám kiszámítása.
    A maximális pontszám a lekérdezés összetettségét tükrözi a klauzulák, oszlopok, 
    csatlakozások és segédlekérdezések alapján.
    """
    def __init__(self, original_text):
        """ Inicializálja a Query objektumot a lekérdezés szintaxisának elemzésével és feldolgozásával.
        Paraméterek:
        original_text (str): Az eredeti SQL lekérdezés szövege.
        syntax_errors (list): A lekérdezés szintaxis hibáinak listája.
        clauses (dict): A lekérdezés klauzuláinak szótára kulcsszó-klauzula párokkal.
        subqueries_raw (list): A lekérdezésben található segédlekérdezések nyers szövege.
        cleaned_query (str): A normalizált és előkészített lekérdezés szövege.
        subqueries (list): A lekérdezésben található segédlekérdezések Query objektumai.
        joins (list): A lekérdezésben található csatlakozások listája.
        tables (set): A lekérdezésben használt táblák halmaza.
        columns (list): A lekérdezésben használt oszlopok listája.
        max_score (int): A lekérdezés maximális pontszáma az összetettség alapján."""
        self.original_text = original_text
        self.syntax_errors, self.clauses, self.subqueries_raw, self.cleaned_query = process_query_syntax(original_text)
        self.subqueries = []
        self.joins = []
        self.tables = set()
        self.columns = []
        if self.clauses:
            self.process_select()
            self.process_from()
            self.process_order_group_where_having()
        # Jelenleg a subquery() stub miatt nem történik feldolgozás
        for sq in self.subqueries_raw:
            self.subqueries.append(Query(sq))
        self.max_score = self.compute_max_score()

    def process_select(self):
        """Feldolgozza a SELECT klauzulát az oszlopok kinyeréséhez."""
        if "SELECT" in self.clauses:
            select_clause = self.clauses["SELECT"]
            if isinstance(select_clause, str):
                normalized = remove_unnecessary_spaces(select_clause)
                if ',' in normalized:
                    cols = [c.strip() for c in normalized.split(',') if c.strip()]
                else:
                    cols = [c for c in normalized.split() if c]
                self.clauses["SELECT"] = cols
                self.columns = cols

    def process_from(self):
        """Feldolgozza a FROM klauzulát a táblák és csatlakozások kinyeréséhez.
        Használja a parse_joins segédfüggvényt a csatlakozások elemzéséhez."""
        if "FROM" in self.clauses:
            from_clause = self.clauses["FROM"]
            joins, tables = parse_joins(from_clause)
            self.joins = joins
            if joins:
                for j in joins:
                    self.tables.add(j[0]); self.tables.add(j[1])
            else:
                for t in tables:
                    self.tables.add(t)

    def process_order_group_where_having(self):
        """Feldolgozza az ORDER, GROUP, WHERE és HAVING klauzulákat a megfelelő formátumra alakításhoz.
        Használja a parse_logical_clause segédfüggvényt a logikai klauzulák elemzéséhez."""
        for key in ("ORDER", "GROUP"):
            if key in self.clauses and isinstance(self.clauses[key], str):
                raw = self.clauses[key]
                if key == "ORDER":
                    parts = [p.strip() for p in raw.split(',') if p.strip()]
                    self.clauses[key] = [p if ("ASC" in p or "DESC" in p) else p + " ASC" for p in parts]
                elif key == "GROUP":
                    self.clauses[key] = [p.strip() for p in raw.replace(' ', ',').split(',') if p.strip()]
        for key in ("WHERE", "HAVING"):
            if key in self.clauses and isinstance(self.clauses[key], str):
                self.clauses[key] = parse_logical_clause(self.clauses[key])

    def compute_max_score(self):
        """Kiszámolja a lekérdezés maximális pontszámát az összetettség alapján.
        A pontszám a klauzulák, oszlopok, csatlakozások és segédlekérdezések számától függ.
        A protípus egyszerűsített pontszámítást használ."""
        if not self.clauses:
            return 0
        score = len(self.clauses.keys())
        for k, v in self.clauses.items():
            if k == "SELECT":
                score += len(v) if isinstance(v, list) else 1
            elif k == "WHERE":
                if isinstance(v, list):
                    score += sum(1 for item in v if item != "AND")
            elif k in ("GROUP", "ORDER"):
                score += len(v) if isinstance(v, list) else 1
        score += len(self.joins) if self.joins else len(self.tables)
        for sq in self.subqueries:
            score += sq.max_score
        return score


def parse_joins(from_clause):
    """A FROM klauzulában található csatlakozásokat elemzi.
    Visszaad egy listát a csatlakozásokról és egy listát a táblákról.
    Minden csatlakozás egy négy elemű listaként van reprezentálva:
    [bal tábla, jobb tábla, feltétel, csatlakozás típusa]."""
    tokens = from_clause.replace('\n', ' ').split()
    joins = []
    tables = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        upper = tok.upper()
        if upper in ("JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS"):
            join_type = tok
            if upper != 'JOIN' and i + 1 < len(tokens) and tokens[i + 1].upper() == 'JOIN':
                join_type += ' JOIN'
                i += 1
            left_table = tokens[i - 1] if i - 1 >= 0 else ''
            right_table = tokens[i + 1] if i + 1 < len(tokens) else ''
            on_index = None
            for j in range(i + 2, len(tokens)):
                if tokens[j].upper() == 'ON':
                    on_index = j
                    break
            condition = ''
            if on_index is not None:
                cond_parts = []
                for k in range(on_index + 1, len(tokens)):
                    if tokens[k].upper() in ("JOIN", "INNER", "LEFT", "RIGHT", "FULL", "CROSS"):
                        break
                    cond_parts.append(tokens[k])
                condition = ' '.join(cond_parts)

            if "RIGHT" in join_type.upper():
                left_table, right_table = right_table, left_table
                join_type = join_type.upper().replace("RIGHT", "LEFT")
                
            parsed_condition = parse_logical_clause(condition.strip())
            joins.append([left_table, right_table, parsed_condition, join_type])
        else:
            tables.append(tok)
        i += 1
    return joins, tables