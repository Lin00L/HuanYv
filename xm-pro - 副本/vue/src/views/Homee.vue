<template>

    <div>
      <RouterView />
      <div>
        <section class="banner">
          <div class="banner-content">
            <h1>数字娱乐资源整合枢纽</h1>
            <p>致力于解决用户在获取小说、电影及动漫等内容时的资源分散、搜索繁琐等痛点</p>
            <p>突破信息壁垒，海量分散的资源集中整理与分类</p>
            <el-button type="primary" size="medium">立即咨询</el-button>
          </div>
        </section>
      </div>


<!--      -->
<!--      <div class="card-container">-->
<!--        <el-card class="resource-card" v-for="(item, index) in resources" :key="index">-->
<!--          &lt;!&ndash; 卡片标题 &ndash;&gt;-->
<!--          <template #title>-->
<!--            <div class="card-title">{{ item.name }}</div>-->
<!--          </template>-->
<!--          &lt;!&ndash; 卡片内容（可根据需求放图片、描述等） &ndash;&gt;-->
<!--          <div class="card-body">-->
<!--            &lt;!&ndash; 这里演示放占位图，实际替换成你的资源路径 &ndash;&gt;-->
<!--            <img :src="item.img" alt="cover" class="cover-img" />-->
<!--            <p class="desc">这里可放资源简介或其他内容</p>-->
<!--          </div>-->
<!--        </el-card>-->
<!--      </div>-->





      </div>

</template>


<script>
  import {defineComponent} from "vue";
  import {DataAnalysis, HomeFilled, MessageBox, SwitchButton} from "@element-plus/icons-vue";
  import { ElCard } from "element-plus";

  export default defineComponent({
    components: {
      SwitchButton,
      DataAnalysis,
      MessageBox,
      HomeFilled,
      ElCard // 注册卡片组件
    },
    data() {
      return {
        // 资源数据：可扩展图片、描述等字段
        resources: [
          { name: "小说", img: "@/assets/homeee/img.png" },
          { name: "电影", cover: "https://via.placeholder.com/100" },
          { name: "动漫", cover: "https://via.placeholder.com/100" },
          { name: "漫画", cover: "https://via.placeholder.com/100" },
          { name: "音乐", cover: "https://via.placeholder.com/100" },
        ],
      };
    },
  });
</script>

<style>

.banner {
  position: absolute;
  width: 100%;
  height: 400px;
  background: url('@/assets/homee/img.png') center/cover no-repeat;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  margin-top: 2px;
}
.banner-content {
  max-width: 800px;
  padding: 0 20px;
  margin-right: auto;
}
.banner-content h1 {
  font-size: 36px;
  margin-bottom: 20px;
}
.banner-content p {
  font-size: 18px;
  margin-bottom: 10px;
  line-height: 1.6;
}
</style>


