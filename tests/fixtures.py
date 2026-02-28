"""测试数据和固定装置"""

SAMPLE_ANSWER = """
According to [1], Python is a high-level programming language that emphasizes code readability.
Python was created by Guido van Rossum and first released in [2], and it has become one of the most popular programming languages.
However, [3] incorrectly states that Python was invented in 1995.
"""

SAMPLE_SOURCES = {
    "1": "Python is a high-level, interpreted programming language that emphasizes code readability and simplicity.",
    "2": "Python was created by Guido van Rossum and first released in 1991.",
    "3": "Java was released in 1995 by Sun Microsystems.",
}

EXPECTED_CITATIONS = [
    ("1", 14, 17),
    ("2", 120, 123),
    ("3", 218, 221),
]
