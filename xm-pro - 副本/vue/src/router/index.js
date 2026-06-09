import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:'/home', name: 'home', meta:{title:'主页'},component:()=>import('../views/Home.vue'),children:[
        {path: 'admin', name: 'admin', meta:{title:'管理员页'}, component: () => import('../views/Admin.vue')},
        {path: 'user', name: 'user', meta:{title:'用户页'}, component: () => import('../views/User.vue')},
        {path: 'novel', name: 'novel', meta:{title:'小说页'}, component: () => import('../views/Novel.vue')},
        {path: 'movie', name: 'movie', meta:{title:'电影页'}, component: () => import('../views/Movie.vue')},
        {path: 'comic', name: 'comic', meta:{title:'漫画页'}, component: () => import('../views/Comic.vue')},
        {path: 'music', name: 'music', meta:{title:'音乐页'}, component: () => import('../views/Music.vue')},
        { path: 'first', name:'first',meta:{title:'首页'},component: () => import('../views/First.vue') },
        {path: 'movie/:id', name: 'movie-detail', meta: {title: '电影详情'},data:{data:""}, component: () => import('../views/movieDetail.vue'), props: true},
        {path: 'movie/:id/:chapter', name: 'show', meta: {title: '电影'},data:{data:""}, component: () => import('../views/Show.vue'), props: true},
        {path: 'novel/:id', name: 'novel-detail', meta: {title: '小说详情'},data:{data:""}, component: () => import('../views/NovelDetail.vue'), props: true},
        {path: 'novel/:id/read/:chapter', name: 'novel-read', meta: {title: '阅读'}, component: () => import('../views/NovelChapter.vue'), props: true},
        {path: 'comic/:id', name: 'comic-detail', meta: {title: '漫画详情'},data:{data:""}, component: () => import('../views/comicDetail.vue'), props: true},
        {path: 'comic/:id/read/:chapter', name: 'comic-read', meta: {title: '漫画'}, component: () => import('../views/comicChapter.vue'), props: true},
        {path: 'ai', name: 'ai', meta:{title:'AI页'}, component: () => import('../views/AI.vue')},
        ]},
    { path: '/login', name:'login',meta:{title:'登录页'},component: () => import('../views/Login.vue') },
    { path: '/register', name:'register',meta:{title:'注册页'},component: () => import('../views/Register.vue') },
    { path: '/password', name:'password',meta:{title:'忘记密码页'},component: () => import('../views/ForgetPassword.vue') },
  ],
})

router.beforeEach((to,from,next) => {
  document.title = to.meta.title
    // 对于需要参数的路由，确保参数存在
  if (to.name === 'novel-detail' || to.name === 'novel-detail-top') {
    if (!to.params.id) {
      // 如果没有ID参数，重定向到小说列表页
      next({ name: 'novel' })
      return
    }
  }
  else if (to.name === 'novel-read' || to.name === 'novel-read-top') {
    if (!to.params.id || !to.params.chapter) {
      // 如果缺少参数，重定向到小说详情页（如果有ID）
      if (to.params.id) {
        next({ name: 'novel-detail', params: { id: to.params.id } })
      } else {
        next({ name: 'novel' })
      }
      return
    }
  }
  next()//必须调用这个函数才能实现跳转
})
export default router