# Notices

The plugin's own code is Apache-2.0, as the rest of this repository. It downloads, on its first run, model weights that are not part of it and come under their own licences:

## Parakeet TDT 0.6B v3

- **Model:** [nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3), © NVIDIA Corporation.
- **Licence:** [Creative Commons Attribution 4.0 International (CC-BY-4.0)](https://creativecommons.org/licenses/by/4.0/legalcode.en).
- **Changes:** the plugin uses its export to ONNX with int8 quantisation, [istupakov/parakeet-tdt-0.6b-v3-onnx](https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx) (CC-BY-4.0) at revision `8f23f0c03c8761650bdb5b40aaf3e40d2c15f1ce`, not NVIDIA's original checkpoint.

## Silero VAD

- **Model:** [Silero VAD](https://github.com/snakers4/silero-vad), © Silero Team, MIT licence; its ONNX file from [istupakov/silero-vad-onnx](https://huggingface.co/istupakov/silero-vad-onnx) at revision `b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6`.

## Libraries it installs

[onnx-asr](https://github.com/istupakov/onnx-asr) (MIT), [onnxruntime](https://github.com/microsoft/onnxruntime) (MIT), [huggingface_hub](https://github.com/huggingface/huggingface_hub) (Apache-2.0), and their dependencies (NumPy, protobuf, flatbuffers, tqdm and others: BSD, MIT, Apache-2.0, PSF, tqdm's MPL-2.0 AND MIT), none of them GPL or AGPL.
