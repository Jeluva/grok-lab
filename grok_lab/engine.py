"""Motor Grok minimo: expande %{PATRON:campo:tipo} a una regex con grupos con nombre."""
import re

from .patterns import BUILTIN

TOKEN = re.compile(r"%\{(\w+)(?::(\w+))?(?::(int|float))?\}")


class GrokError(Exception):
    pass


class Grok:
    def __init__(self, pattern, custom=None):
        self.patterns = dict(BUILTIN)
        self.patterns.update(custom or {})
        self.types = {}
        self.fields = set()
        self.regex = re.compile("^" + self._expand(pattern, ()) + "$")

    def _expand(self, text, stack):
        def repl(m):
            name, field, typ = m.groups()
            if name not in self.patterns:
                raise GrokError(f"patron desconocido: {name}")
            if name in stack:
                raise GrokError(f"patron recursivo: {name}")
            inner = self._expand(self.patterns[name], stack + (name,))
            if not field:
                return f"(?:{inner})"
            if field in self.fields:
                raise GrokError(f"campo repetido: {field}")
            self.fields.add(field)
            if typ:
                self.types[field] = typ
            return f"(?P<{field}>{inner})"
        return TOKEN.sub(repl, text)

    def match(self, line):
        """Devuelve dict de campos o None si la linea no matchea."""
        m = self.regex.match(line.rstrip("\n"))
        if not m:
            return None
        out = {}
        for k, v in m.groupdict().items():
            if v is not None and self.types.get(k) == "int":
                v = int(v)
            elif v is not None and self.types.get(k) == "float":
                v = float(v)
            out[k] = v
        return out


def load_custom(path):
    """Archivo de patrones propios: lineas 'NOMBRE regex'; '#' son comentarios."""
    custom = {}
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                raise GrokError(f"{path}:{n}: formato 'NOMBRE regex'")
            custom[parts[0]] = parts[1]
    return custom
