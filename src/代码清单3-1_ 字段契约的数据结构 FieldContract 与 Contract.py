@dataclass(frozen=True)
class FieldContract:
    name: str
    type: str
    nullable: bool
    constraints: dict[str, object]
    evolution: str
    description: str

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "type": self.type,
            "nullable": self.nullable,
            "constraints": dict(self.constraints),
            "evolution": self.evolution,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, object]) -> FieldContract:
        constraints_raw = data.get("constraints")
        constraints: dict[str, object] = (
            dict(constraints_raw) if isinstance(constraints_raw, dict) else {}
        )
        return cls(
            name=str(data.get("name", "")),
            type=str(data.get("type", "")),
            nullable=bool(data.get("nullable", False)),
            constraints=constraints,
            evolution=str(data.get("evolution", "")),
            description=str(data.get("description", "")),
        )


@dataclass(frozen=True)
class Contract:
    fields: tuple[FieldContract, ...]
    version: str = CONTRACT_VERSION

    def by_name(self) -> dict[str, FieldContract]:
        return {field.name: field for field in self.fields}

    def to_dict(self) -> dict[str, object]:
        return {
            "version": self.version,
            "fields": [field.to_dict() for field in self.fields],
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, object]) -> Contract:
        raw_fields = data.get("fields")
        fields: list[FieldContract] = []
        if isinstance(raw_fields, list):
            for item in raw_fields:
                if isinstance(item, dict):
                    fields.append(FieldContract.from_dict(item))
        return cls(version=str(data.get("version", "")), fields=tuple(fields))