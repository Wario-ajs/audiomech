// Captura do som do motor sem tratamento do aparelho (ADR-003).
import { AudioQuality, IOSOutputFormat, type RecordingOptions, type RecordingSource } from 'expo-audio';

export const FONTES: RecordingSource[] = ['unprocessed', 'voice_recognition', 'mic'];

export const opcoesCaptura = (fonte: RecordingSource): RecordingOptions => ({
  extension: '.m4a',
  sampleRate: 48000,
  numberOfChannels: 1,
  bitRate: 192000,
  isMeteringEnabled: true,
  android: { outputFormat: 'mpeg4', audioEncoder: 'aac', audioSource: fonte },
  // atalho: no iOS o gravador usa o modo padrão do sistema (pode filtrar); trocar pelo fluxo PCM antes de publicar no iOS.
  ios: { outputFormat: IOSOutputFormat.MPEG4AAC, audioQuality: AudioQuality.MAX },
  web: { mimeType: 'audio/webm', bitsPerSecond: 192000 },
});
