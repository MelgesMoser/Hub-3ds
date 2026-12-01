# 3º DS

Site da turma 3º DS, desenvolvido com React e Vite.

## Google Calendar

O calendário usa Google Identity Services no navegador e a API REST do Google Calendar. Ele lê, cria e exclui eventos do calendário principal da conta conectada. O acesso é solicitado explicitamente pelo botão **Conectar Google Calendar** e o token fica apenas em memória durante a sessão.

O site está publicado no Firebase Hosting do projeto Google Cloud `hub-3ds-site`, em <https://hub-3ds-site.web.app>. Para habilitar o Calendar nesse domínio:

1. Abra [as credenciais OAuth do projeto](https://console.cloud.google.com/apis/credentials?project=hub-3ds-site), ative a **Google Calendar API** se ainda não estiver ativa e configure a tela de consentimento OAuth.
2. Crie um cliente OAuth do tipo **Aplicativo da Web** e adicione `https://hub-3ds-site.web.app` em **Origens JavaScript autorizadas**. Para desenvolvimento local, adicione também `http://localhost:5173`.
3. Copie `.env.example` para `.env.local` e preencha `VITE_GOOGLE_CLIENT_ID` com o ID de cliente gerado (formato `...apps.googleusercontent.com`). O código não usa API key para autorizar o acesso à agenda; não coloque API keys nem segredos OAuth no front-end.
4. Rode `npm run deploy` para reconstruir e publicar com o Client ID. Depois abra o site e escolha **Conectar Google Calendar** para aprovar o acesso da sua conta.

O Client ID identifica o site e é público. O acesso à agenda só é concedido quando você aprova o consentimento do Google; o escopo usado é `calendar.events.owned`, limitado a calendários que você possui.

O formulário mantém as categorias, o nome de quem criou e o responsável como propriedades privadas do evento, além do título, descrição, data e horário reconhecidos pelo Google Calendar. Imagens/thumbnail do formulário antigo dependiam de um endpoint `/api/upload`, que não existe neste projeto, então não fazem parte da gravação na API Google.

## Desenvolvimento

```sh
npm install
npm run dev
```
