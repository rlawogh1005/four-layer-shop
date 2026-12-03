"""청구서."""
import io


class Invoice:
    def __init__(self, customer, lines, total):
        self.customer = customer
        self.lines = lines
        self.total = total

    def line_count(self):
        return len(self.lines)

    def render(self):
        """같은 호출(write)을 줄마다 되풀이한다."""
        out = io.StringIO()
        out.write("=" * 32 + "\n")
        out.write("청구서\n")
        out.write(f"고객  {self.customer}\n")
        out.write(f"건수  {self.line_count()}\n")
        out.write("-" * 32 + "\n")
        for line in self.lines:
            out.write(line + "\n")
        out.write("-" * 32 + "\n")
        out.write(f"합계  {self.total}\n")
        out.write("=" * 32 + "\n")
        out.write("감사합니다\n")
        return out.getvalue()


def export_invoice(invoice, path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(invoice.render())
    return path
