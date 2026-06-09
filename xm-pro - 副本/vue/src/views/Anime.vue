<template>

  <div>
    <div class="card">
      <el-input style="width:300px;height: 50px;margin-right: 10px" v-model="data.name" placeholder="请输入设备名称查询" prefix-icon="Search"></el-input>
      <el-button type="primary" style="font-size: 18px">查询</el-button>
      <el-button type="warning" style="font-size: 18px">重置</el-button>
    </div>
    <div class="card">
      <el-button type="primary" style="font-size: 18px">新增设备</el-button>
      <el-button type="warning" style="font-size: 18px">批量删除</el-button>
      <el-button type="info" style="font-size: 18px">导入设备</el-button>
      <el-button type="success" style="font-size: 18px">导出设备</el-button>
    </div>
    <div class="card">
      <el-table :data="data.tableData" stripe style="height: 300px;font-size: 18px">
        <el-table-column label="设备编号" prop="equipId" style="font-size: 20px"/>
        <el-table-column label="设备名称" prop="equipName" style="font-size: 20px"/>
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
  tableData:[
    {id:1,equipId:"001",equipName:"你好世界"},
    {id:2,equipId:"002",equipName:"你好晴天"},
    {id:3,equipId:"003",equipName:"你好雨天"},
    {id:4,equipId:"004",equipName:"你好今天"},
    {id:5,equipId:"005",equipName:"你好明天"},
    {id:6,equipId:"006",equipName:"你好你好"},
  ],
  PageNumber:1,
  pageSize:10,
  total:50
})
</script>

<style scoped>
.card {
  width: 2025px;
  background-color: white;
  padding: 20px;
  border-radius: 5px;
  box-shadow: 0 0 10px #578fd5;
  text-align: center;
  margin-bottom: 5px
}
</style>