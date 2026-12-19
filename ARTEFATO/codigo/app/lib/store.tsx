// Cadastro salvo no aparelho.
// atalho: armazenamento local, trocar pela API com tenant_id (TSK-002). Só dados fictícios até lá.
import { CLIENTES_EXEMPLO, VEICULOS_EXEMPLO, normalizarPlaca, proximoId, type Cliente, type NovoCliente, type NovoVeiculo, type Veiculo } from '@/lib/cadastro';
import { THEME } from '@/lib/theme';
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as React from 'react';
import { Text, View } from 'react-native';

type Dados = { clientes: Cliente[]; veiculos: Veiculo[] };
type Store = Dados & {
  falha: string;
  addCliente: (c: NovoCliente) => string;
  addVeiculo: (v: NovoVeiculo) => string;
};

const CHAVE = 'audiomech.cadastro.v1';
const EXEMPLOS: Dados = { clientes: CLIENTES_EXEMPLO, veiculos: VEICULOS_EXEMPLO };
const Contexto = React.createContext<Store | null>(null);

export function StoreProvider({ children }: { children: React.ReactNode }) {
  const [dados, setDados] = React.useState<Dados | null>(null);
  const [falha, setFalha] = React.useState('');
  const somenteLeitura = React.useRef(false);

  React.useEffect(() => {
    AsyncStorage.getItem(CHAVE)
      .then((s) => setDados(s ? JSON.parse(s) : EXEMPLOS))
      .catch(() => {
        // não grava por cima do que não conseguimos ler
        somenteLeitura.current = true;
        setFalha('Não foi possível ler os dados salvos. Novos cadastros não serão guardados.');
        setDados(EXEMPLOS);
      });
  }, []);

  if (!dados)
    return (
      <View className="flex-1 items-center justify-center bg-background">
        <Text style={{ color: THEME.mutedForeground }}>Carregando…</Text>
      </View>
    );

  const gravar = (novo: Dados) => {
    setDados(novo);
    if (!somenteLeitura.current)
      AsyncStorage.setItem(CHAVE, JSON.stringify(novo)).catch(() => setFalha('Não foi possível salvar no aparelho.'));
  };

  const valor: Store = {
    ...dados,
    falha,
    addCliente: (c) => {
      const id = proximoId(dados.clientes);
      gravar({ ...dados, clientes: [...dados.clientes, { ...c, id, nome: c.nome.trim(), contato: c.contato.trim() }] });
      return id;
    },
    addVeiculo: (v) => {
      const id = proximoId(dados.veiculos);
      gravar({ ...dados, veiculos: [...dados.veiculos, { ...v, id, placa: normalizarPlaca(v.placa) } as Veiculo] });
      return id;
    },
  };
  return <Contexto.Provider value={valor}>{children}</Contexto.Provider>;
}

export function useStore() {
  const store = React.useContext(Contexto);
  if (!store) throw new Error('useStore fora do StoreProvider');
  return store;
}
