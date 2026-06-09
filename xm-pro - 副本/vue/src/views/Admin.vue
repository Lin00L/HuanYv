<template>

  <div>
    <div class="card" style="margin-bottom: 5px">
      <el-input style="width:300px;height: 50px;margin-right: 10px" v-model="data.name" placeholder="请输入用户id查询" prefix-icon="Search"></el-input>
      <el-button type="primary" style="font-size: 18px">查询</el-button>
      <el-button type="warning" style="font-size: 18px">重置</el-button>
    </div>
    <div class="card" style="margin-bottom: 5px">
      <el-button type="primary" style="font-size: 18px">新增用户</el-button>
      <el-button type="warning" style="font-size: 18px">批量删除</el-button>
      <el-button type="warning" style="font-size: 18px">修改信息</el-button>

    </div>
    <div class="card" style="margin-bottom: 5px">
      <el-table :data="data.userData" stripe style="height: 300px;font-size: 18px">
        <el-table-column label="用户id" prop="id" style="font-size: 20px"/>
        <el-table-column label="用户密码" prop="passwd" style="font-size: 20px"/>
        <el-table-column label="用户名称" prop="name" style="font-size: 20px"/>
      </el-table>

      <div style="margin: 15px 0">
        <el-pagination
            v-model:current-page="data.PageNumber"
            v-model:page-size="data.pageSize"
            :size="data.pageSize"
            :page-sizes="[5,10,15,20]"
            background
            layout="total, prev, pager, next,jumper"
            :total="data.total"
        />
      </div>

    </div>
  </div>

</template>

<script setup>

import {reactive} from "vue";
import {Search} from '@element-plus/icons-vue';

const data = reactive({
  name:null,
  userData:[
    {id:100,passwd:222,name:"紫怡"},
  ],
  PageNumber:1,
  pageSize:10,
  total:50
})
</script>

<style scoped>



</style>