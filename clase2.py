import hashlib
import json
import time
from dataclasses import dataclass


@dataclass
class Block:
	index: int
	timestamp: float
	data: str
	previous_hash: str
	hash: str


class Blockchain:
	def __init__(self) -> None:
		self.chain: list[Block] = [self._create_genesis_block()]

	def _create_genesis_block(self) -> Block:
		timestamp = time.time()
		genesis_hash = self._calculate_hash(0, timestamp, "Bloque génesis", "0")
		return Block(
			index=0,
			timestamp=timestamp,
			data="Bloque génesis",
			previous_hash="0",
			hash=genesis_hash,
		)

	def _calculate_hash(
		self, index: int, timestamp: float, data: str, previous_hash: str
	) -> str:
		content = f"{index}{timestamp}{data}{previous_hash}".encode("utf-8")
		return hashlib.sha256(content).hexdigest()

	def add_block(self, data: str) -> Block:
		previous_block = self.chain[-1]
		index = previous_block.index + 1
		timestamp = time.time()
		block_hash = self._calculate_hash(index, timestamp, data, previous_block.hash)

		new_block = Block(
			index=index,
			timestamp=timestamp,
			data=data,
			previous_hash=previous_block.hash,
			hash=block_hash,
		)
		self.chain.append(new_block)
		return new_block

	def validate(self) -> tuple[bool, str]:
		for i in range(1, len(self.chain)):
			current = self.chain[i]
			previous = self.chain[i - 1]

			expected_hash = self._calculate_hash(
				current.index,
				current.timestamp,
				current.data,
				current.previous_hash,
			)

			if current.hash != expected_hash:
				return (
					False,
					"\n".join(
						[
							f"False: el bloque {current.index} fue alterado.",
							f"Dato actual del bloque: {current.data}",
							f"Hash guardado en el bloque: {current.hash}",
							f"Hash recalculado con el contenido actual: {expected_hash}",
							"Como esos hashes no coinciden, la blockchain ya no es íntegra.",
						]
					),
				)

			if current.previous_hash != previous.hash:
				return (
					False,
					"\n".join(
						[
							f"False: el bloque {current.index} no apunta correctamente al bloque anterior.",
							f"Hash anterior guardado en el bloque actual: {current.previous_hash}",
							f"Hash real del bloque anterior: {previous.hash}",
							"Como la referencia al bloque anterior es distinta, la cadena se rompió.",
						]
					),
				)

		return (
			True,
			"True: todos los bloques conservan su hash original y cada uno apunta al hash del bloque anterior.",
		)

	def is_valid(self) -> bool:
		return self.validate()[0]

	def print_chain(self) -> None:
		for block in self.chain:
			print(f"Bloque {block.index}")
			print(f"  Timestamp: {block.timestamp}")
			print(f"  Data: {block.data}")
			print(f"  Previous Hash: {block.previous_hash}")
			print(f"  Hash: {block.hash}")
			print("-" * 60)


def main() -> None:
	print("=== Caso de uso: Blockchain simple ===")

	blockchain = Blockchain()
	blockchain.add_block("Transferencia: Ana -> Luis, $50")
	blockchain.add_block("Transferencia: Luis -> Marta, $20")
	blockchain.add_block("Transferencia: Marta -> Carlos, $10")

	print("\nCadena de bloques original:")
	blockchain.print_chain()

	is_valid, explanation = blockchain.validate()
	print(f"\n¿La blockchain es válida? {is_valid}")
	print(explanation)

	block_1 = blockchain.chain[1]
	original_data = block_1.data
	original_hash = block_1.hash

	print("\nIntento de manipulación (rompe inmutabilidad)...")
	print("Cambio realizado: en el bloque 1 el monto pasa de $50 a $5000 sin recalcular su hash.")
	print(f"Dato original del bloque 1: {original_data}")
	print(f"Hash original guardado del bloque 1: {original_hash}")
	block_1.data = "Transferencia: Ana -> Luis, $5000"
	recalculated_hash = blockchain._calculate_hash(
		block_1.index,
		block_1.timestamp,
		block_1.data,
		block_1.previous_hash,
	)
	print(f"Dato modificado del bloque 1: {block_1.data}")
	print(f"Hash que sigue guardado en el bloque 1: {block_1.hash}")
	print(f"Hash nuevo si se recalculara con el dato modificado: {recalculated_hash}")

	print("\nCadena tras manipulación:")
	blockchain.print_chain()

	is_valid, explanation = blockchain.validate()
	print(f"\n¿La blockchain sigue siendo válida? {is_valid}")
	print(explanation)


if __name__ == "__main__":
	main()
