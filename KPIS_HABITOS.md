# 📊 KPIs de Hábitos - Documentação

## O que foi implementado

Um painel completo de **KPIs (Indicadores-Chave de Desempenho)** para monitorar e metrificar o progresso dos seus hábitos.

---

## 📈 Métricas Disponíveis

### 1. **Taxa de Conclusão Geral** (Principal)
- **O que é:** Percentual médio de hábitos completados na semana
- **Cálculo:** Total de conclusões / Total de possibilidades (hábitos × 7 dias)
- **Uso:** Visão geral do seu comprometimento com os hábitos

### 2. **Tendência** (Comparativa)
- **O que é:** Comparação entre esta semana e a semana anterior
- **Indicador:** 
  - 🟢 **Verde (+)** = Melhorando
  - 🔴 **Vermelho (-)** = Piorando
  - 🟡 **Amarelo (=)** = Mantendo
- **Uso:** Entender se você está progredindo ou regredindo

### 3. **Melhor Hábito** (Destaque)
- **O que é:** O hábito com melhor taxa de conclusão
- **Visualização:** Percentual + Nome do hábito
- **Uso:** Identificar qual hábito você tem mais consistência

### 4. **Maior Sequência** (Motivação)
- **O que é:** Dias consecutivos completados do hábito com melhor streak
- **Cálculo:** Contagem regressiva desde hoje até o primeiro dia incompleto
- **Uso:** Acompanhar séries de consecutivos (motivante!)

### 5. **Ranking de Performance** (Comparativo)
- **O que é:** Lista ordenada de todos os hábitos por taxa de conclusão
- **Informações por Hábito:**
  - Posição no ranking (1º, 2º, 3º...)
  - Taxa de conclusão (%)
  - Dias completados (X/7)
  - Streak atual (dias consecutivos)
  - Barra de progresso visual

---

## 🎨 Design Visual

### Cards de KPI
- **Cores Codificadas:**
  - 🔵 **Azul**: Taxa de Conclusão Geral (principal)
  - 🔴/🟢/🟡 **Dinâmica**: Tendência (muda de cor conforme direção)
  - 🟠 **Amarelo/Ouro**: Melhor Hábito
  - 🔥 **Laranja/Vermelho**: Maior Sequência

### Elementos
- Ícones contextuais (alvo, medal, fire, etc.)
- Valores grandes e legíveis
- Descrições concisas
- Animações suaves no hover

### Ranking Visual
- Números posicionais em círculos
- Barra de progresso animada
- Informações condensadas e organizadas
- Hover effects interativos

---

## 📊 Como Interpretar os Dados

### Taxa de Conclusão
```
0-20%   = Iniciando, estabelecendo hábitos
20-40%  = Em desenvolvimento
40-60%  = Bom progresso
60-80%  = Muito bom, consistente
80-100% = Excelente, hábitos consolidados
```

### Tendência
```
+10% ou mais    = Ótimo, você está melhorando muito
+1% a +10%     = Bom, melhorando gradualmente
0%              = Mantendo nível anterior
-1% a -10%     = Atenção, regredindo
-10% ou menos  = Risco, hábitos em risco
```

---

## 🔧 Implementação Técnica

### Backend (Python/Flask)
Funções adicionadas em `app.py`:

1. **`calcular_kpis_habitos(lista_habitos, dias)`**
   - Calcula todas as métricas principais
   - Retorna dicionário com KPIs

2. **`calcular_streak(habito, dias)`**
   - Calcula sequência consecutiva
   - Valida dias em ordem reversa

3. **`calcular_tendencia(lista_habitos)`**
   - Compara semana atual vs. anterior
   - Retorna diferença e direção

### Frontend (HTML/CSS)
- Template atualizado: `templates/habitos.html`
- Estilos novos: Seção `/* KPIs - MÉTRICAS DE HÁBITOS */` em `style.css`
- Responsive design para mobile e desktop

---

## 📱 Responsividade

### Desktop (1200px+)
- 4 cards KPI em grid (2 linhas)
- Ranking com layout completo

### Tablet (768px - 1200px)
- 2 cards KPI por linha
- Ranking compacto

### Mobile (até 768px)
- 1 card KPI por linha
- Ranking simplificado com layout empilhado

---

## 🚀 Recursos Futuros (Ideias)

- [ ] Exportar relatório de hábitos (PDF)
- [ ] Gráficos de progresso histórico
- [ ] Metas customizáveis por hábito
- [ ] Notificações de lembretes
- [ ] Análise de tendências mensais/anuais
- [ ] Comparação com outros usuários (opcional)
- [ ] Tags/categorias para hábitos
- [ ] Definir prioridades de hábitos

---

## 💡 Dicas de Uso

1. **Verifique a Tendência** - Se estiver negativa, considere ajustar seus hábitos
2. **Acompanhe Sequências** - Tente bater recordes pessoais de consecutivos
3. **Use o Ranking** - Compare seus hábitos e identifique quais precisam de atenção
4. **Defina Metas** - Aponte para aumentar a Taxa de Conclusão gradualmente
5. **Revise Semanalmente** - Acompanhe o progresso toda semana

---

## ✅ Checklist de Verificação

- ✅ KPIs calculados corretamente
- ✅ Ranking atualiza conforme marcações
- ✅ Tendência compara semanas
- ✅ Streak calcula consecutivos
- ✅ Design responsivo funcionando
- ✅ Cores e ícones semanticamente corretos
- ✅ Integração com tabela de hábitos

---

**Última atualização:** 17/07/2026  
**Versão:** 1.0
