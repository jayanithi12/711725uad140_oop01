from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
  major: int
  minor: int
  patch: int

  @classmethod
  def parse(cls, text: str) -> "Version":
    major_s, minor_s, patch_s = text.strip().split(".")
    return cls(int(major_s), int(minor_s), int(patch_s))

  def __str__(self) -> str:
    return f"{self.major}.{self.minor}.{self.patch}"


releases = [Version.parse(t) for t in ["1.10.0", "1.9.2", "2.0.0", "1.9.10"]]
print([str(v) for v in sorted(releases)])
print(max(releases))
print(Version.parse("1.2.3") == Version(1, 2, 3))
