class Message:
	def __init__(self, text):
		self.text = text
class Encoder:
	def __init__(self, message):
		self.message = message
	def encode(self):
		if not self.message.text:
			return ""
		result = []
		prev_char = self.message.text[0]
		count = 1
		for char in self.message.text[1:]:
			if char == prev_char:
				count += 1
			else:
				result.append(f"{prev_char}{count}")
				prev_char = char
				count = 1
		result.append(f"{prev_char}{count}")
		print(self.message, self.message.text)
		return ",".join(result)
class Decoder:
	def __init__(self, encoded_text):
		self.encoded_text = encoded_text

	def decode(self):
		if not self.encoded_text:
			return ""
		parts = self.encoded_text.split(",")
		decoded = ""
		for part in parts:
			if len(part) < 2:
				continue
			char = part[0]
			count = int(part[1:])
			decoded += char * count
		return decoded
if __name__ == "__main__":
	msg = Message("aaa33bbbb44cc")
	encoder = Encoder(msg)
	encoded = encoder.encode()
	print("Encoded:", encoded)
	decoder = Decoder(encoded)
	decoded = decoder.decode()
	print("Decoded:", decoded)
