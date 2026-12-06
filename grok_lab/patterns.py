"""Biblioteca de patrones Grok basicos (subconjunto compatible con Logstash)."""

BUILTIN = {
    "INT": r"[+-]?\d+",
    "NUMBER": r"[+-]?(?:\d+\.\d+|\d+|\.\d+)",
    "WORD": r"\w+",
    "NOTSPACE": r"\S+",
    "SPACE": r"\s*",
    "DATA": r".*?",
    "GREEDYDATA": r".*",
    "QUOTEDSTRING": r'"(?:[^"\\]|\\.)*"',
    "IPV4": r"(?:\d{1,3}\.){3}\d{1,3}",
    "IP": r"%{IPV4}",
    "HOSTNAME": r"[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?",
    "USER": r"[a-zA-Z0-9._-]+",
    "URIPATH": r"(?:/[^\s?#\"]*)+",
    "URIPARAM": r"\?\S*",
    "URIPATHPARAM": r"%{URIPATH}(?:%{URIPARAM})?",
    "MONTH": r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)",
    "HTTPDATE": r"\d{2}/%{MONTH}/\d{4}:\d{2}:\d{2}:\d{2} [+-]\d{4}",
    "TIMESTAMP_ISO8601": r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:[.,]\d+)?(?:Z|[+-]\d{2}:?\d{2})?",
    "LOGLEVEL": r"(?:DEBUG|INFO|WARN(?:ING)?|ERROR|FATAL|TRACE)",
    "HTTPVERB": r"(?:GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)",
    # Formatos completos
    "COMMONAPACHELOG": (
        r'%{IP:client} %{USER:ident} %{USER:auth} \[%{HTTPDATE:timestamp}\] '
        r'"%{HTTPVERB:verb} %{URIPATHPARAM:request} HTTP/%{NUMBER:httpversion}" '
        r"%{INT:status:int} (?:%{INT:bytes:int}|-)"
    ),
    "COMBINEDAPACHELOG": r"%{COMMONAPACHELOG} %{QUOTEDSTRING:referrer} %{QUOTEDSTRING:agent}",
    "APPLOG": r"%{TIMESTAMP_ISO8601:timestamp} %{LOGLEVEL:level} %{NOTSPACE:logger} - %{GREEDYDATA:message}",
}
